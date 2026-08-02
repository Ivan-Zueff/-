import asyncio
import time
from collections import deque
from bleak import BleakScanner, BleakClient
from uuid import UUID
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

HR_SERVICE_UUID = UUID("0000180d-0000-1000-8000-00805f9b34fb")
HR_CHAR_UUID    = UUID("00002a37-0000-1000-8000-00805f9b34fb")

# Буфер данных для графика: храним последние N значений
MAX_POINTS = 60  # секунд (по 1 значению в секунду)
bpm_buffer = deque(maxlen=MAX_POINTS)
time_buffer = deque(maxlen=MAX_POINTS)
start_time = None

def parse_hr_value(data: bytearray):
    flags = data[0]
    bpm = None
    if flags & 0x01 == 0:
        bpm = data[1]
    else:
        bpm = int.from_bytes(data[1:3], byteorder='little')
    return bpm

async def scan_for_hr_device(timeout=10.0):
    print("Сканирование устройств с сервисом Heart Rate (180D)...")
    devices = await BleakScanner.discover(timeout=timeout, return_adv=True)

    hr_devices = []
    for d in devices:
        if isinstance(d, str):
            continue
        uuids = d.metadata.get("uuids", [])
        if HR_SERVICE_UUID in uuids:
            hr_devices.append(d)

    if not hr_devices:
        print("Устройства с сервисом Heart Rate не найдены.")
        return None

    device = hr_devices[0]
    print(f"Нашёл датчик: {device.name or device.address} ({device.rssi} dBm)")
    return device

class HRMonitorApp:
    def __init__(self):
        self.client = None
        self.connected = False
        self.latest_bpm = None

        # Настройка графика
        plt.style.use("dark_background")
        self.fig, self.ax = plt.subplots(figsize=(10, 5))
        self.line, = self.ax.plot([], [], color="#48BB78", linewidth=2)
        self.ax.set_title("ЧСС в реальном времени", fontsize=16)
        self.ax.set_xlabel("Время (сек)", fontsize=12)
        self.ax.set_ylabel("ЧСС (уд/мин)", fontsize=12)
        self.ax.set_ylim(40, 200)
        self.ax.grid(True, linestyle="--", alpha=0.3)

        self.text_bpm = self.ax.text(
            0.05, 0.95, "", transform=self.ax.transAxes,
            fontsize=18, fontweight="bold", color="#FFFFFF",
            verticalalignment="top", bbox=dict(boxstyle="round", facecolor="#2B6CB0", alpha=0.8)
        )

    def update_plot(self, frame):
        # Перерисовываем линию по текущим данным
        x = list(time_buffer)
        y = list(bpm_buffer)

        if len(x) > 1:
            self.line.set_data(x, y)
            self.ax.relim()
            self.ax.autoscale_view()

        # Обновляем текст с текущим значением
        if self.latest_bpm is not None:
            self.text_bpm.set_text(f"ЧСС: {self.latest_bpm} уд/мин")
        else:
            self.text_bpm.set_text("ЧСС: —")

        return self.line, self.text_bpm

    async def connect_and_listen(self, device):
        async with BleakClient(device) as client:
            self.client = client
            self.connected = True
            print("Подключено. Подписка на уведомления ЧСС...")
            await client.start_notify(HR_CHAR_UUID, self.notify_handler)

            try:
                while True:
                    await asyncio.sleep(1)
            except KeyboardInterrupt:
                print("\nОстановка подписки...")
            finally:
                await client.stop_notify(HR_CHAR_UUID)
                self.connected = False

    def notify_handler(self, sender: int, data: bytearray):
        bpm = parse_hr_value(data)
        if bpm is not None and 40 <= bpm <= 200:  # фильтр явных выбросов
            self.latest_bpm = bpm
            global start_time
            if start_time is None:
                start_time = time.time()
            current_time = time.time() - start_time

            bpm_buffer.append(bpm)
            time_buffer.append(current_time)
            # print(f"ЧСС: {bpm} уд/мин (t={current_time:.1f})")  # можно раскомментировать для логов

async def run_app():
    # 1. Сканируем и подключаемся
    device = await scan_for_hr_device(timeout=15.0)
    if device is None:
        return

    # 2. Создаём приложение-график
    app = HRMonitorApp()

    # 3. Запускаем анимацию matplotlib в том же потоке (она блокирует)
    # А Bluetooth-слушатель запускаем в asyncio параллельно через FuncAnimation callback
    def animation_callback(frame):
        # Этот callback вызывается из потока matplotlib; мы просто возвращаем обновление графика.
        # Данные приходят через notify_handler в asyncio, а здесь только перерисовка.
        return app.update_plot(frame)

    ani = FuncAnimation(
        app.fig,
        animation_callback,
        interval=200,  # перерисовка каждые 200 мс
        blit=True
    )

    # 4. Запускаем asyncio-цикл параллельно с matplotlib
    loop = asyncio.get_running_loop()
    await loop.run_in_executor(None, plt.show)
    # После закрытия окна matplotlib цикл завершится

if __name__ == "__main__":
    try:
        asyncio.run(run_app())
    except Exception as e:
        print(f"Произошла ошибка: {e}")

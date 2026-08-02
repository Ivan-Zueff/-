import customtkinter as ctk
import json
from datetime import datetime

# Настройка внешнего вида
ctk.set_appearance_mode("Dark")          # "Light" или "Dark"
ctk.set_default_color_theme("blue")      # "blue", "green", "dark-blue"

class DataCollectorApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Сбор персональных данных")
        self.geometry("500x600")

        # Заголовок
        self.lbl_title = ctk.CTkLabel(
            self,
            text="Заполните форму",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        self.lbl_title.pack(pady=20)

        # Поля ввода
        self.entry_name = self._create_entry("ФИО")
        self.entry_email = self._create_entry("E-mail")
        self.entry_phone = self._create_entry("Телефон")
        self.entry_address = self._create_entry("Адрес")

        # Кнопка
        self.btn_submit = ctk.CTkButton(
            self,
            text="Сохранить данные",
            command=self.submit_data,
            height=40,
            font=ctk.CTkFont(weight="bold")
        )
        self.btn_submit.pack(pady=25)

        # Статусная строка
        self.lbl_status = ctk.CTkLabel(self, text="", text_color="gray")
        self.lbl_status.pack()

    def _create_entry(self, placeholder_text):
        frame = ctk.CTkFrame(self, fg_color="transparent")
        frame.pack(fill="x", padx=30, pady=10)

        label = ctk.CTkLabel(frame, text=placeholder_text, anchor="w")
        label.pack(fill="x")

        entry = ctk.CTkEntry(frame, placeholder_text="Введите значение")
        entry.pack(fill="x")
        return entry

    def submit_data(self):
        name = self.entry_name.get().strip()
        email = self.entry_email.get().strip()
        phone = self.entry_phone.get().strip()
        address = self.entry_address.get().strip()

        errors = []
        if not name:
            errors.append("ФИО обязательно")
        if "@" not in email or "." not in email:
            errors.append("Некорректный E-mail")
        if not phone:
            errors.append("Телефон обязателен")

        if errors:
            self.lbl_status.configure(text="\n".join(errors), text_color="#FF5555")
            return

        data = {
            "name": name,
            "email": email,
            "phone": phone,
            "address": address,
            "timestamp": datetime.now().isoformat()
        }

        try:
            with open("user_data.json", "a", encoding="utf-8") as f:
                # Каждая запись — отдельная строка JSON (JSON Lines)
                f.write(json.dumps(data, ensure_ascii=False) + "\n")
            self.lbl_status.configure(text="Данные успешно сохранены!", text_color="#55FF55")
        except Exception as e:
            self.lbl_status.configure(text=f"Ошибка записи: {e}", text_color="#FF5555")

if __name__ == "__main__":
    app = DataCollectorApp()
    app.mainloop()

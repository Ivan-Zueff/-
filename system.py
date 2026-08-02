import sys,keyword
print('Версия Python:',sys.version)
print('Местонахождение интерпритатора Python:',sys.executable)
print('Путь поиска модулей Python:')
for folder in sys.path:
    print(folder)
print('Ключевые слова Python:')
for word in keyword.kwlist:
    print(word)

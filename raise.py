day=32
try:
    if day>31:
        raise ValueError('Неверный номер дня')
    #Здесь можно добавить другие инструкции для выполнения.
except ValueError as msg:
    print('Программа нашла ошибку',msg)
finally:
    print('Но сегодня все равно прекрасный день.')

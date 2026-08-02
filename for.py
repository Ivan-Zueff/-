chars=['A','B','C']
fruit=('Apple','Banana','Cherry')
info={'name':'Mike','ref':'Python','sys':'Win'}
print('Элементы: \t',end='')
for item in chars:
    print(item,end='')
print('\nПронумерованные:\t',end='')
for item in enumerate(chars):
    print(item,end='')
print('\nЗигзаг: \t',end='')
for item in zip(chars,fruit):
    print(item,end='')
print('\nПарами:')
for key,value in info.items():
    print(key,'=',value)

import random
num=random.randint(1,20)
flag=True
guess=0
print('Отгадай число от 1 до 20:' , end=' ')
while flag:# пока переменная flag сохраняет значение True.
  guess=input()
  if not guess.isdigit():
     print('Ошибка! Вводите только числа от 1 до 20')
     break
  elif int(guess)<num:
     print ('Слишком мало, попробуйте ещё раз:',end='')
  elif int(guess)>num:
     print('Слишком много, попробуйте ещё раз:',end='')
  else:
     print('Правильно, мое число'+guess)
     flag=False

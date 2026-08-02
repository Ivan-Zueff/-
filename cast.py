num1=input('Пожалуйста, введите целое число:')
num2=input('Теперь введите ещё одно целое число:')
print('Были введены:',type(num1),type(num2))
total=num1+num2
print('Итого:',total,type(total))
total=int(num1)+int(num2)
print('Итого:',total,type(total))
total=float(num1)+float(num2)
print('Итого:'+str(total),type(total))

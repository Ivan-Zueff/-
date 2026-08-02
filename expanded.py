item=0.70
rate=1.05
tax=item*rate
total=item+tax
print('Item:\t','{:.20f}'.format(item))
print('Налог:\t','{:.20f}'.format(tax))
print('Сумма:\t','{:.20f}'.format(total))

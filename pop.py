basket=['Яблоко','Булочка','Кола']
crate=['Яйцо','Инжир','Виноград']
print('Список Basket:',basket)
print('Элементов в списке Basket:',len(basket))
basket.append('Чернослив')
print('Добавлено:',basket)
print('Последний удаленный элемент:',basket.pop())
print('Список Basket:',basket)
basket.extend(crate)
print('Добавлено:',basket)
del basket[1]
print('Удаленный элемент:',basket)
del basket[1:3]
print('Срез удален:',basket)

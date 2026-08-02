def quick_sort(array):
    if len(array)>1:
        pivot=int(len(array)-1)
        less=[];more=[]
        #Здесь добавляется код из второго шага.
        for element in range(len(array)):
            value=array[element]
            if element !=pivot:
                if value<array[pivot]:
                    less.append(value)
                else:
                    more.append(value)
        quick_sort(less);quick_sort(more)
        print('\tМеньше:',less,'\tОпорный элемент:',array[pivot],'\tБольше:',more)
        array[:]=less+[array[pivot]]+more
        print('\t\t...Слияние:',array)
array=[5,3,1,2,6,4]
print('Быстрая сортировка...\nМассив:',array)
quick_sort(array)
print('Массив:',array)

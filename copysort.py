def copy_sort(array):
    copy=array[:]
    sorted_copy=[]
    #Здесь добавляется последовательность действий для выполнения алгоритма.
    while len(copy)>0:
        minimum=0
        for element in range(0,len(copy)):
            if copy[element]<copy[minimum]:
                minimum=element
        print('\tУдаляем',copy[minimum],\
                'Из',copy)
        sorted_copy.append(copy.pop(minimum))
    return sorted_copy
array=[5,3,1,2,6,4]
print('Сортировка с копированием...\nМассив:',array)
print('Копия:',copy_sort(array))
print('Массив:',array)

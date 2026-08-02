def insertion_sort(array):

    for index in range(1,len(array)):
        value=array[index]
        #Здесь добавляется последовательность действий для выполнения алгоритма.
        while array[index-1]>value and index>=1:
            array[index]=array[index-1]
            index-=1
        array[index]=value
        
        print('\tРассматривается элемент[',index,'] из',array)

array=[5,3,1,2,6,4]
print('Сортировка вставками...\nМассив:',array)
insertion_sort(array)
print('Массив:',array)

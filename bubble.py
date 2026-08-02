def bubble_sort(array):

    for index in range(len(array)):
        #Здесь добавляется последовательность действий для выполнения алгоритма.
        for element in range((len(array)-1)-index):
            if array[element]>array[element+1]:
                array[element],array[element+1]=array[element+1],array[element]

                print('\tРассматривается элемент[',element,\
                      ']to',array)
array=[5,3,1,2,6,4]
print('Сортировка пузырьком..\nМассив:',array)
bubble_sort(array)
print('Массив:',array)

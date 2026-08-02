for i in range(1,4):
    for j in range(1,4):
        if i==1 and j==1:
            print('Продолжить внутренний циклб когда i=1 j=1')
            continue
        if i==2 and j==1:
            print('Прервать внутренний цикл, когда i=2 j=1')
            break
        print('Работает i=',i,'j=',j)
        

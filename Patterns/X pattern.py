rows=int(input())
for row in range(1,rows+1):
    for col in range(1,rows+1):
        if row==col or row+col==rows+1:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
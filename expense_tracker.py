expenses=[]
total=0
while True:
    print('1.Add expense')
    print('2,View  expenses')
    print('3.Total number expenses')
    print('4.Exit')
    yourchoice=input('enter your choice:')
    if yourchoice=='1':
        expense=input('enter expense:')
        expenses.append(expense)
        total=total+1
    elif yourchoice=='2':
        if len(expenses)==0:
            print('There is no expense')
        else:
            for item in expenses:
                print(item)
    elif yourchoice=='3':
        print('The total number of expenses:',total)
    elif  yourchoice=='4':
        break
    else:
        print('	Invalid chooice')
print('Good job on tracking down your expenses!')

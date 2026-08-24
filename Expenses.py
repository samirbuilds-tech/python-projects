#                          :=  EXPENSE TRACKER  =:

expenseslist = []
print("welcome To your expense tracker")
 # ADD EXPENSES 
while True:
    print("=====Menu=====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Spending")
    print("4. Exit")
    
    choice = int(input("Enter your choice: "))
    if(choice == 1):
        date = input("Enter the date: ")
        category = input("Enetr the category: ")
        discription = input("Please give more detail: ")
        amount = float(input("Enter the amount: "))
        
        expense = {
            "date": date,
            "category":category,
            "discription": discription,
            "amount": amount    
        }
        expenseslist.append(expense)
        print("\n Done broo. expense is added succesfully")
     
     # VIEW ALL EXPENSES   
    elif(choice == 2):
        if (len(expenseslist)==0):
            print("NO expenses added")
        else:
            print("This is your expenses")
            count = 1
            for eachexpense in expenseslist:
                print(f"expense number {count} -> {eachexpense["date"]}, {eachexpense["category"]}, {eachexpense["discription"]}, {eachexpense["amount"]}")
                count = count + 1
     
     # VIEW TOTAL SPENDING           
    elif(choice == 3):
        total = 0
        for eachexpense in expenseslist:
            total = total + eachexpense["amount"]
        
        print("\n Total expense", total)
       
    # EXIT 
    elif(choice == 4): 
        print("Thank you for using our system ") 
        break
    else:
        print("Invalid choice")

# Expense Tracker Project

expenses = [] # list of expenses in form of dictionary
print("Welcome to Expense Tracker")


while True:
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Amount Spend")
    print("4. Exit")

    choice = int(input('Please Enter Your Choice :'))

#ADD Expense
    if(choice == 1 ):
       date = str(input("Which date are you spend money ?"))
       category = input("Which type of item did you spend money ?")
       description = input("Enter more detail about items ?")
       amount = float(input('Enter the amount'))


       expense = {
           "date":date,
           "category":category,
           "description":description,
           'amount':amount
       }


       expenses.append(expense)

       print("\n DONE . Expense is added successfully")

# 2.VIEW ALL EXPENSES
    elif(choice == 2):
        if(len(expenses) == 0):
            print("No Expenses Added.")
        else:
            print("===== ALL The Expenses ===== ")
            count= 1
            for eachSpend in expenses:
                print(f"Spend amount Number {count} -> {eachSpend['date']}, {eachSpend["category"]}, {eachSpend["description"]}, {eachSpend["amount"]} ")
                count = count + 1

# 3. View Total Spending
    elif (choice == 3):
        total = 0
        for eachSpend in expenses:
            total = total + eachSpend['amount']  
        print ("\n TOTAL AMOUNT = " , total)


# Exit

    elif(choice == 4):
        print(  "Thanks you for use this System")
        break
    else:
        print("ERROR , Invaild choice. try vaild option ")
                             
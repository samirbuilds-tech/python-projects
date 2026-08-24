# ================== BANKING MANAGEMENT SUSTEM ===============

accounts =[]
 
class Account:
    def __init__(self, acc_no, name, balance):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance
        
        
    def deposit(self,amount):
         self.balance += amount
         print("Money deposited successfully.")
         
          
    def withdraw(self,amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Money withdraw successfully.")
            

    def display(self):
        print("\n ----- Account details -----")
        print("Account no", self.acc_no)
        print("Name", self.name)
        print("Balance", self.balance)
 
    

# FUNCTIONS TO CREATE ACCCOUNT
def create_account():
    acc_no = input("Enter account number: ")
    name = input("Enter the name: ")
    balance =float(input("Enter initial balance: "))
    
    account = Account(acc_no, name, balance)
    accounts.append(account)
    print("Account created successfully. \n")
    

# Function to find account 
def find_account(acc_no):  
    for account in accounts:
        if account.acc_no == acc_no:
            return account
        return None
    
        
# Deposit function     
def deposit_money():
    acc_no = input("Enter account number: ")
    account = find_account(acc_no)
    
    if account:
        amount = float(input("Enter deposit amount: "))
        account.deposit(amount)
    else:
        print("Account not found.")
        
        
# withdraw function 
def withdraw_money():
    acc_no = input("Enter account number: ")
    account = find_account(acc_no)
    
    if account:
        amount = float(input("Enter withdraw ammount: "))
        account.withdraw(amount)
    else:
        print("Account not found.")


# check balance
def check_balance():
    acc_no = input("Enter account number: ")
    account = find_account(acc_no)
    
    if account:
        account.display()
    else:
        print("Account not found.")


# Display all accounts 
def display_all():
    if len(accounts) == 0:
        print("NO Accounts available.")
    else:
        for account in accounts:
            account.display()


while True:
 print("========== BANK MANAGEMENT SYSTEM ===========")
 print("1. Create account")
 print("2. Deposit money")
 print("3. Withdraw money")
 print("4. Check balance")
 print("5. Display all acoounts")
 print("6. Exit")
 print("===========================")
 
 choice = input("Enter your choice: ")
 
 
 if choice == "1":
     create_account()
       
 elif choice == "2":
     deposit_money()
     
 elif choice == "3":
     withdraw_money()
    
 elif choice == "4":
     check_balance()
     
 elif choice == "5":
     display_all()
     
     
 elif choice == "6":
     print("Thank you for using our bank.") 
     break
 
 else:
     print("Invalid choice.")
     

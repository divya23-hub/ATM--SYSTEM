from datetime import datetime
from datetime import datetime

current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
print(current_time)

balance = 5000
pin = "1234"
transaction_history = []

def check_balance():
    current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
    print(f"Current Balance: ${balance}")
    transaction_history.append(f"[{current_time}] Checked Balance: ${balance}")

def withdraw():

    global balance

    amount = float(input("\nEnter amount to withdrawn: $"))

    if amount <= 0:
        print("Invalid amount")
        return

    balance -= amount

    current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    history = f"\n[{current_time}] Withdrawn: ${amount}"

    print(history)  

    transaction_history.append(history)

    print(f"\nRemaining Balance: ${balance}") 

def deposite():
    global balance

    amount = float(input("\nEnter amount to deposit: $"))

    if amount <= 0:
        print("Invalid amount")
        return

    balance += amount

    current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    history = f"\n[{current_time}] Deposited: ${amount}"

    print(history)   # <-- Does this print the time?

    transaction_history.append(history)

    print(f"Remaining Balance: ${balance}")
       
def show_transaction_history():
    
    if len(transaction_history) == 0:
        print("No transactions yet.")
    else:
        print("\n----- Transaction History -----")
        for transaction in transaction_history:
            print(transaction)  
    current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
    transaction_history.append(f"[{current_time}] Checked Balance: ₹{balance}")

pin = "1234"
def authentication():
    attempts = 3
    while attempts > 0:
        entered_pin=input("Enter your 4-digit PIN:")
        if entered_pin == pin:
            print("Login Successfully!")
            return True
        else:
            attempts -= 1
            print(f"Incorrect PIN! Attempts left:{attempts}")
    print("Your account has been locked!")        
    return False

def change_pin():
    global pin
    old_pin= input("Enter current PIN:")
    if old_pin == pin:
        new_pin =  input("Enter new 4-digit PIN:")
        confirm_pin = input("Confirm new PIN:")
        if new_pin==confirm_pin:
            pin = new_pin
            print("PIN changed successfully:")
        else:
            print("PINs do not match!")       
    else:
        print("Incorrect current PIN!")
    current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
    transaction_history.append(f"[{current_time}] PIN Changed")    

if authentication():

    while True:

        print("=" * 50 )
        print("               ATM MENU")
        print("=" * 50 )
        print("1. Check Balance")
        print("2. Withdraw")
        print("3. Deposit")
        print("4. Transaction History")
        print("5. Change PIN")
        print("6. PIN Authentication")
        print("7. Exit")

        choice = input("Enter Your Choice:")

        if choice == "1":
            check_balance()

        elif choice == "2":
            withdraw()

        elif choice == "3": 
            deposite()   

        elif choice == "4":
            show_transaction_history()

        elif choice == "5":
            change_pin()   

        elif choice == "6": 
            authentication()

        elif choice == "7": 
            print("Thank you for using ATM!")   
            break
        else:
            print("Invalid choice")  
            
       
        check = input("Type 'y' to continue or 'n' to exit: ").lower()
        if check == "n":
            print("Thank you for using ATM!")
            break
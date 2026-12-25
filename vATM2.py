
# virtual Automated Transaction Machine 
import json
import datetime as dt


# Initializing json files

for filename in ["Accounts.json", "Transaction_logs.json"]:
    try:
        with open(filename, "r", encoding="utf-8") as file:
            json.load(file)

    except FileNotFoundError:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump([], file, indent=4)


def user_manual():
    manual = """
                
        |============================|
        |         USER MANUAL        |
        |============================|
        |    1. Create Account       |
        |    2. Know Details         |
        |    3. Withdraw Money       |
        |    4. Deposit Money        |
        |    5. Check logs           |
        |    6. Exit                 |
        |============================|
    """
    print(manual)

user_manual()


# Create Account

def create_acc():

    acc_confirmation = input("Enter the Account Number: ")

    if len(acc_confirmation) == 12 and acc_confirmation.isdigit():

        with open("Accounts.json", "r", encoding="utf-8") as file:
            data = json.load(file)

        for acc in data:
            if acc["Account Number"] == acc_confirmation:
                print("Account is Already present")
                return

        else:
            task1 = input("Account not present. Create it? (y/n): ").lower().strip()

            if task1 == "y":
                account = {}

                acc_holder_name = input("Enter the Account Holder Name: ").strip()
                if not acc_holder_name:
                    print("Name cannot be empty")
                    return

                acc_balance = input("Enter the Account balance: ")

                try:
                    acc_balance = int(acc_balance)
                    if acc_balance < 0:
                        print("Balance cannot be negative")
                        return
                except ValueError:
                    print("Please enter valid whole numbers only")
                    return

                acc_pin = input("Enter the Account pin: ")

                if len(acc_pin) != 4 or not acc_pin.isdigit():
                    print("PIN must contain exactly 4 digits")
                    return

                account["Account Number"] = acc_confirmation 
                account["Holder Name"] = acc_holder_name
                account["Account Balance"] = acc_balance
                account["Account Pin"] = acc_pin

                data.append(account)
                with open("Accounts.json", "w", encoding="utf-8") as file:
                    json.dump(data, file, indent=4)
                print("Account Added")

            elif task1 == "n":
                return 
            else: 
                print("Please Enter Designated tasks only!")
    else:
        print("Please Enter Valid 12 digit only")


# know user data

def know_user_data():

    user_acc = input("Enter Your Account Number: ")
    user_pin = input("Enter Your Account PIN: ")
    if len(user_acc) == 12 and user_acc.isdigit():

        # search user account
        with open("Accounts.json", "r", encoding="utf-8") as file:
            data = json.load(file)
        # for checking if the account present in file 
        for acc in data:
            if acc["Account Number"] == user_acc and acc["Account Pin"] == user_pin:
                print("Account found!")
                print("Account Number:", acc["Account Number"])
                print("Holder Name:", acc["Holder Name"])
                print("Account Balance:", acc["Account Balance"])
                break
        else:
            print("Your account is not created or you are entering wrong acc no.")
            return
    else: 
        print("Please Enter Valid 12 Digit Account Number")


# withdraw block

def withdraw():
    
    acc_num = input("Enter Account Number: ")

    if len(acc_num) == 12 and acc_num.isdigit():

        with open("Accounts.json", "r", encoding="utf-8") as file:
            data = json.load(file)

        # for checking if the account present in file 
        for acc in data:
            if acc["Account Number"] == acc_num:
                print("Account found!")
                break

        else:
            print("Your account is not created or you are entering wrong acc no.")
            return

        acc_pin = input("Enter Account PIN: ")

        if acc["Account Pin"] == acc_pin:

            withdrawing_amnt = input("Enter Amount to withdraw: ")

            try:
                amnt = int(withdrawing_amnt)
            except ValueError:
                print("Please use whole numbers only")
                return

            balance = int(acc["Account Balance"])

            if amnt > balance or amnt <= 0:
                print("Please enter Amount within the account balance!")  

            elif amnt <= balance:

                acc["Account Balance"] = balance - amnt
                with open("Transaction_logs.json", "r", encoding="utf-8") as t1_file:
                    logs = json.load(t1_file)

                transactions = {}
                transactions["Account Number"] = acc_num
                transactions["Operation"] = "Withdraw"
                transactions["Date and Time"] = dt.datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
                transactions["Withdrawal Amount"] = amnt
                transactions["Account Balance"] = acc["Account Balance"]

                logs.append(transactions)

                with open("Accounts.json", "w", encoding="utf-8") as file:
                    json.dump(data, file, indent=4)

                with open("Transaction_logs.json", "w", encoding="utf-8") as t1_file:
                    json.dump(logs, t1_file, indent=4)

                print("Withdrawal Successful!")
                print("Remaining Balance:", acc["Account Balance"])
        else:
            print("Please Use correct PIN!")
    else:
        print("Please enter 12 digits valid account number")

# deposit money 

def deposit():

    acc_num = input("Enter Account Number: ")

    if len(acc_num) == 12 and acc_num.isdigit():

        with open("Accounts.json", "r", encoding="utf-8") as file:
            data = json.load(file)

        # for checking if the account present in file 
        for acc in data:
            if acc["Account Number"] == acc_num:
                print("Account found!")
                break

        else:
            print("Your account is not created or you are entering wrong acc no.")
            return

        acc_pin = input("Enter Account PIN: ")

        if acc["Account Pin"] == acc_pin:
            deposit_amnt = input("Enter Amount to Deposit: ")

            try:
                amount = int(deposit_amnt)
            except ValueError:
                print("Please enter whole numbers only")
                return
            
            if amount > 0:
                acc["Account Balance"] = int(acc["Account Balance"]) + amount
                with open("Transaction_logs.json", "r", encoding="utf-8") as t2_file:
                    logs = json.load(t2_file)

                transactions = {}
                transactions["Account Number"] = acc_num
                transactions["Operation"] = "Deposit"
                transactions["Date and Time"] = dt.datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
                transactions["Deposit Amount"] = amount
                transactions["Account Balance"] = acc["Account Balance"]
                logs.append(transactions)

                with open("Transaction_logs.json", "w", encoding="utf-8") as t2_file:
                    json.dump(logs, t2_file, indent=4)

                with open("Accounts.json", "w", encoding="utf-8") as file:
                    json.dump(data, file, indent=4)

                print("Transaction Successful")
                print("Updated Balance:", acc["Account Balance"])
            else:
                print("Please Enter Positive integers only")
        else:
            print("Please Use correct PIN!")

def check_logs():

    found = False
    user_acc = input("Enter the Account Number: ")
    user_pin = input("Enter the Account PIN: ")

    if len(user_acc) == 12 and user_acc.isdigit():

        with open("Accounts.json", "r", encoding="utf-8") as file1:
            accounts = json.load(file1)

        for a in accounts:
            if a["Account Number"] == user_acc:
                break

        else:
            print("Account Not found")
            return

        if a["Account Pin"] != user_pin:
            print("Wrong pin")
            return

        with open("Transaction_logs.json", "r", encoding="utf-8") as file:
            logs = json.load(file)

        for acc in logs:

            # Supports both old and new transaction log keys
            if acc.get("Account Number", acc.get("Account Num")) == user_acc:

                print("\nOperation:", acc["Operation"])
                print("Date and Time:", acc["Date and Time"])

                if acc["Operation"] == "Deposit":
                    print("Deposit Amount:", acc.get("Deposit Amount", acc.get("Deposite amount")))

                elif acc["Operation"] == "Withdraw":
                    print("Withdrawal Amount:", acc.get("Withdrawal Amount", acc.get("Withdrawn amount")))

                print("Account Balance:", acc["Account Balance"])

                found = True

        if not found:
            print("No Transaction logs present")

    else:
        print("Please Enter Valid Account number")


# user requests

while True:

    user_req = input("Enter the Task: ").lower().strip()

    if user_req == "exit":
        print("Thanks for Using!")
        break 

    elif user_req == "create account":
        create_acc()

    elif user_req == "know details":
        know_user_data()

    elif user_req == "withdraw money":
        withdraw()

    elif user_req == "deposit money":
        deposit()

    elif user_req == "check logs":
        check_logs()

    else:
        print("Invalid task. Please enter a valid task!")

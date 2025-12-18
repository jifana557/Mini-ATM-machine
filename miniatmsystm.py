def atm_menu():
    print("\n-----ATM MENU------")
    print("1.check balance")
    print("2.Deposit money")
    print("3.withdraw money")
    print("4.exit")

def atm():
    balance=500000
    pin=8371
    print("welcome to mini ATM")


    for attempt in range(3):
        user_pin=int(input("enter your PIN: "))
        if user_pin==pin:
            print("Log in successful !")
            break
        else:
            print("Incorrect PIN.try again.")
    else:
        print("too many attempts!ATM locked.")
        return
    while True:
        atm_menu()
        choice=input("enter your choice:")
        if choice=="1":
            print(f"your current balance is: {balance}rs")
        elif choice=="2":
            amount=float(input("enter the amount to deposit:"))
            if amount>0:
                balance+=amount
                print(f"{amount}rs deposited successfully!")
                print(f"updated balance:{balance}rs")
            else:
                print("invalid amount !")
        elif choice=="3":
            amount=float(input("enter the amount to withdraw:"))
            if amount <=0:
                print("invalid amount")
            elif amount>balance:
                print("insufficient balance")
            else:
                balance-=amount
                print(f"please collect your cash:{amount}rs")
                print(f"remaining balance:{balance}rs")
        elif choice=="4":
            print("thank you for using the ATM!")
            break
        else:
            print("invalid choice! please try!")
atm()






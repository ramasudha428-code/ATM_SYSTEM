# ===========================
# ATM SYSTEM
# Main Program
# ===========================

from services.authentication import authenticate_user
from services.balance_service import check_balance
from services.deposit_service import deposit
from services.withdraw_service import withdraw
from services.transfer_service import transfer
from services.statement_service import mini_statement
from services.pin_service import change_pin


def show_menu():
    print("\n" + "=" * 40)
    print("         WELCOME TO ATM")
    print("=" * 40)
    print("1. Balance Enquiry")
    print("2. Cash Deposit")
    print("3. Cash Withdrawal")
    print("4. Fund Transfer")
    print("5. Mini Statement")
    print("6. Change PIN")
    print("7. Exit")
    print("=" * 40)


def main():

    print("=" * 40)
    print("        ATM SYSTEM")
    print("=" * 40)

    account_number = authenticate_user()

    if account_number is None:
        print("\nLogin Failed.")
        return

    # Main Menu
    while True:

        show_menu()

        choice = input("Enter Your Choice : ")

        if choice == "1":
            check_balance(account_number)

        elif choice == "2":
            deposit(account_number)

        elif choice == "3":
            withdraw(account_number)

        elif choice == "4":
            transfer(account_number)

        elif choice == "5":
            mini_statement(account_number)

        elif choice == "6":
            change_pin(account_number)

        elif choice == "7":
            print("\nThank You For Using Our ATM")
            print("Please Collect Your Card")
            break

        else:
            print("\nInvalid Choice")


if __name__ == "__main__":
    main()

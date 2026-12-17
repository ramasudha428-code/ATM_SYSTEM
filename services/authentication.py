# ==========================================
# Authentication Service
# ==========================================

from database.file_handler import load_users
from config.settings import MAX_LOGIN_ATTEMPTS


def authenticate_user():

    users = load_users()

    print("\n========== LOGIN ==========")

    account_number = input("Enter Account Number : ").strip()

    # Check whether account exists
    if account_number not in users:
        print("\nAccount Not Found.")
        return None

    # Check account status
    if users[account_number]["status"] == "BLOCKED":
        print("\nYour Account is Blocked.")
        print("Please Contact Your Bank.")
        return None

    attempts = 0

    while attempts < MAX_LOGIN_ATTEMPTS:

        pin = input("Enter 4-Digit PIN : ").strip()

        if pin == users[account_number]["pin"]:

            print("\nLogin Successful")
            print(f"Welcome {users[account_number]['name']}")

            return account_number

        else:

            attempts += 1

            remaining = MAX_LOGIN_ATTEMPTS - attempts

            if remaining > 0:
                print(f"\nIncorrect PIN.")
                print(f"Remaining Attempts : {remaining}")

    # Block account after maximum attempts
    users[account_number]["status"] = "BLOCKED"

    from database.file_handler import save_users
    save_users(users)

    print("\nMaximum Login Attempts Reached.")
    print("Your Account Has Been Blocked.")

    return None

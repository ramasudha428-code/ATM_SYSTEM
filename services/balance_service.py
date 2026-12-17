# ==========================================
# Balance Service
# ==========================================

from database.file_handler import load_users
from datetime import datetime


def check_balance(account_number):

    # Load all users
    users = load_users()

    # Check if account exists
    if account_number not in users:
        print("\nAccount Not Found.")
        return

    # Get customer details
    customer = users[account_number]

    # Display balance information
    print("\n" + "=" * 45)
    print("         BALANCE ENQUIRY")
    print("=" * 45)
    print(f"Account Number : {customer['account_number']}")
    print(f"Customer Name  : {customer['name']}")
    print(f"Available Balance : ₹{customer['balance']}")
    print(f"Date & Time    : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
    print("=" * 45)

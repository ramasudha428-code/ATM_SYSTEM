# ==========================================
# Deposit Service
# ==========================================

from database.file_handler import (
    load_users,
    save_users,
    load_transactions,
    save_transactions
)

from datetime import datetime
import uuid


def deposit(account_number):

    # Load users
    users = load_users()

    # Check account exists
    if account_number not in users:
        print("\nAccount Not Found.")
        return

    # Deposit amount
    try:
        amount = float(input("\nEnter Deposit Amount : ₹"))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Invalid Amount.")
        return

    # Update balance
    users[account_number]["balance"] += amount

    # Save updated users
    save_users(users)

    # Load transactions
    transactions = load_transactions()

    # Create transaction
    transaction = {
        "transaction_id": str(uuid.uuid4())[:8].upper(),
        "account_number": account_number,
        "type": "DEPOSIT",
        "amount": amount,
        "balance": users[account_number]["balance"],
        "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    }

    # Save transaction
    transactions.append(transaction)
    save_transactions(transactions)

    # Display receipt
    print("\n" + "=" * 40)
    print("      CASH DEPOSIT SUCCESSFUL")
    print("=" * 40)
    print(f"Deposited Amount : ₹{amount:.2f}")
    print(f"Available Balance: ₹{users[account_number]['balance']:.2f}")
    print("=" * 40)

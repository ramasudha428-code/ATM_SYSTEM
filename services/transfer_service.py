# ==========================================
# Transfer Service
# ==========================================

from database.file_handler import (
    load_users,
    save_users,
    load_transactions,
    save_transactions
)

from datetime import datetime
import uuid


def transfer(sender_account):

    users = load_users()

    # Check sender account
    if sender_account not in users:
        print("\nSender Account Not Found.")
        return

    # Receiver account
    receiver_account = input("\nEnter Receiver Account Number : ").strip()

    # Receiver exists?
    if receiver_account not in users:
        print("\nReceiver Account Not Found.")
        return

    # Check receiver account status
    if users[receiver_account]["status"] == "BLOCKED":
        print("\nReceiver Account is Blocked. Cannot transfer.")
        return

    # Same account check
    if sender_account == receiver_account:
        print("\nYou cannot transfer money to your own account.")
        return

    # Amount
    try:
        amount = float(input("Enter Transfer Amount : ₹"))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Invalid Amount.")
        return

    # Balance check
    if users[sender_account]["balance"] < amount:
        print("\nInsufficient Balance.")
        return

    # Update balances
    users[sender_account]["balance"] -= amount
    users[receiver_account]["balance"] += amount

    # Save updated users
    save_users(users)

    # Load transactions
    transactions = load_transactions()

    # Sender transaction
    sender_transaction = {
        "transaction_id": str(uuid.uuid4())[:8].upper(),
        "account_number": sender_account,
        "type": "TRANSFER SENT",
        "receiver_account": receiver_account,
        "amount": amount,
        "balance": users[sender_account]["balance"],
        "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    }

    # Receiver transaction
    receiver_transaction = {
        "transaction_id": str(uuid.uuid4())[:8].upper(),
        "account_number": receiver_account,
        "type": "TRANSFER RECEIVED",
        "sender_account": sender_account,
        "amount": amount,
        "balance": users[receiver_account]["balance"],
        "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    }

    transactions.append(sender_transaction)
    transactions.append(receiver_transaction)

    save_transactions(transactions)

    # Success message
    print("\n" + "=" * 45)
    print("        FUND TRANSFER SUCCESSFUL")
    print("=" * 45)
    print(f"Transferred Amount : ₹{amount:.2f}")
    print(f"Receiver Account   : {receiver_account}")
    print(f"Available Balance  : ₹{users[sender_account]['balance']:.2f}")
    print("=" * 45)

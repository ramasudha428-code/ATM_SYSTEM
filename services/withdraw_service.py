# ==========================================
# Withdraw Service
# ==========================================

from database.file_handler import (
    load_users,
    save_users,
    load_transactions,
    save_transactions,
    load_atm_cash,
    save_atm_cash
)

from datetime import datetime
import uuid


def withdraw(account_number):

    users = load_users()
    atm_cash = load_atm_cash()

    # Check account exists
    if account_number not in users:
        print("\nAccount Not Found.")
        return

    # Read amount
    try:
        amount = float(input("\nEnter Withdrawal Amount : ₹"))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        if amount % 100 != 0:
            print("Amount must be in multiples of ₹100.")
            return

    except ValueError:
        print("Invalid Amount.")
        return

    # Check customer balance
    if users[account_number]["balance"] < amount:
        print("\nInsufficient Account Balance.")
        return

    # Calculate ATM total cash
    total_cash = (
        atm_cash["100"] * 100 +
        atm_cash["200"] * 200 +
        atm_cash["500"] * 500 +
        atm_cash["2000"] * 2000
    )

    if total_cash < amount:
        print("\nATM has insufficient cash.")
        return

    # -------- Check Note Combination --------
    remaining = amount
    temp_cash = atm_cash.copy()
    dispensed_notes = {}

    for note in [2000, 500, 200, 100]:
        key = str(note)
        dispensed_notes[key] = 0
        while remaining >= note and temp_cash[key] > 0:
            temp_cash[key] -= 1
            remaining -= note
            dispensed_notes[key] += 1

    if remaining > 0:
        print("\nATM cannot dispense this exact combination of notes. Try another amount.")
        return

    # -------- Update Customer Balance & ATM Cash --------
    users[account_number]["balance"] -= amount
    save_users(users)
    save_atm_cash(temp_cash)

    # -------- Save Transaction --------
    transactions = load_transactions()

    transaction = {
        "transaction_id": str(uuid.uuid4())[:8].upper(),
        "account_number": account_number,
        "type": "WITHDRAW",
        "amount": amount,
        "balance": users[account_number]["balance"],
        "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    }

    transactions.append(transaction)
    save_transactions(transactions)

    # -------- Receipt --------
    print("\n" + "=" * 45)
    print("      CASH WITHDRAWAL SUCCESSFUL")
    print("=" * 45)
    print(f"Withdrawn Amount : ₹{amount:.2f}")
    print("Dispensed Notes  :")
    for note, count in dispensed_notes.items():
        if count > 0:
            print(f"  - ₹{note} x {count}")
    print(f"Available Balance: ₹{users[account_number]['balance']:.2f}")
    print("Please Collect Your Cash.")
    print("=" * 45)

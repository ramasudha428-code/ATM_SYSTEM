# ==========================================
# Statement Service
# ==========================================

from database.file_handler import load_transactions


def mini_statement(account_number):

    transactions = load_transactions()

    print("\n")
    print("=" * 75)
    print("                    MINI STATEMENT")
    print("=" * 75)

    found = False

    for transaction in transactions:

        if transaction["account_number"] == account_number:

            found = True

            print(f"Transaction ID : {transaction['transaction_id']}")
            print(f"Type           : {transaction['type']}")
            print(f"Amount         : ₹{transaction['amount']}")
            print(f"Balance        : ₹{transaction['balance']}")
            print(f"Date           : {transaction['date']}")
            print("-" * 75)

    if not found:
        print("No Transactions Found.")

    print("=" * 75)

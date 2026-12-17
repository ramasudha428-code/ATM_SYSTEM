# ==========================================
# Receipt Service
# ==========================================

import os
from datetime import datetime


def generate_receipt(account_number,
                     transaction_type,
                     amount,
                     balance):

    folder = "receipts"

    if not os.path.exists(folder):
        os.makedirs(folder)

    filename = os.path.join(
        folder,
        f"{account_number}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    )

    with open(filename, "w") as file:

        file.write("=" * 40 + "\n")
        file.write("           SKPB BANK ATM\n")
        file.write("=" * 40 + "\n")

        file.write(f"Account Number : {account_number}\n")
        file.write(f"Transaction     : {transaction_type}\n")
        file.write(f"Amount          : ₹{amount}\n")
        file.write(f"Balance         : ₹{balance}\n")
        file.write(
            f"Date            : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n"
        )

        file.write("=" * 40 + "\n")
        file.write("Thank You For Banking With Us\n")
        file.write("=" * 40 + "\n")

    print("\nReceipt Generated Successfully.")
    print("Saved As :", filename)

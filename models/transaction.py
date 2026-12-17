# =====================================
# Transaction Model
# =====================================

from datetime import datetime


class Transaction:

    def __init__(self,
                 transaction_id,
                 account_number,
                 transaction_type,
                 amount,
                 balance):

        self.transaction_id = transaction_id
        self.account_number = account_number
        self.transaction_type = transaction_type
        self.amount = amount
        self.balance = balance
        self.date = datetime.now().strftime("%d-%m-%Y %H:%M:%S")


    def to_dictionary(self):

        return {
            "transaction_id": self.transaction_id,
            "account_number": self.account_number,
            "type": self.transaction_type,
            "amount": self.amount,
            "balance": self.balance,
            "date": self.date
        }

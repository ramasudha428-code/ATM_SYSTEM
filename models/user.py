# =====================================
# User Model
# =====================================

class User:

    def __init__(self,
                 account_number,
                 name,
                 pin,
                 mobile,
                 balance,
                 status):

        self.account_number = account_number
        self.name = name
        self.pin = pin
        self.mobile = mobile
        self.balance = balance
        self.status = status


    def display(self):

        print("\nCustomer Details")
        print("---------------------------")
        print("Account Number :", self.account_number)
        print("Name           :", self.name)
        print("Mobile         :", self.mobile)
        print("Balance        :", self.balance)
        print("Status         :", self.status)

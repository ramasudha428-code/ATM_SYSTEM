import json
import os


# -----------------------------
# File Paths
# -----------------------------

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

USERS_FILE = os.path.join(BASE_DIR, "data", "users.json")
TRANSACTIONS_FILE = os.path.join(BASE_DIR, "data", "transactions.json")
ATM_CASH_FILE = os.path.join(BASE_DIR, "data", "atm_cash.json")


# -----------------------------
# Read Users
# -----------------------------

def load_users():

    with open(USERS_FILE, "r") as file:
        return json.load(file)


# -----------------------------
# Save Users
# -----------------------------

def save_users(users):

    with open(USERS_FILE, "w") as file:
        json.dump(users, file, indent=4)


# -----------------------------
# Read Transactions
# -----------------------------

def load_transactions():

    with open(TRANSACTIONS_FILE, "r") as file:
        return json.load(file)


# -----------------------------
# Save Transactions
# -----------------------------

def save_transactions(transactions):

    with open(TRANSACTIONS_FILE, "w") as file:
        json.dump(transactions, file, indent=4)


# -----------------------------
# Read ATM Cash
# -----------------------------

def load_atm_cash():

    with open(ATM_CASH_FILE, "r") as file:
        return json.load(file)


# -----------------------------
# Save ATM Cash
# -----------------------------

def save_atm_cash(cash):

    with open(ATM_CASH_FILE, "w") as file:
        json.dump(cash, file, indent=4)

# ==========================================
# Validator
# ==========================================


def is_valid_pin(pin):
    """
    Check whether PIN is exactly 4 digits.
    """
    return pin.isdigit() and len(pin) == 4


def is_valid_amount(amount):
    """
    Check whether amount is greater than zero.
    """
    return amount > 0


def is_multiple_of_100(amount):
    """
    ATM allows only multiples of 100.
    """
    return amount % 100 == 0


def account_exists(users, account_number):
    """
    Check whether account exists.
    """
    return account_number in users


def has_sufficient_balance(balance, amount):
    """
    Check whether balance is enough.
    """
    return balance >= amount

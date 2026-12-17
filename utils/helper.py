# ==========================================
# Helper Functions
# ==========================================

import uuid
from datetime import datetime


def generate_transaction_id():
    """
    Generate unique transaction ID.
    """
    return "TXN" + str(uuid.uuid4())[:8].upper()


def current_datetime():
    """
    Return current date and time.
    """
    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")


def mask_account_number(account_number):
    """
    Show only last 4 digits.
    Example:
    10010001 -> XXXX0001
    """
    return "XXXX" + account_number[-4:]


def line():
    """
    Print separator line.
    """
    print("=" * 50)

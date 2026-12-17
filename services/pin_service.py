# ==========================================
# PIN Service
# ==========================================

from database.file_handler import load_users, save_users


def change_pin(account_number):

    # Load users
    users = load_users()

    # Check account exists
    if account_number not in users:
        print("\nAccount Not Found.")
        return

    # Verify current PIN
    current_pin = input("\nEnter Current PIN : ").strip()

    if current_pin != users[account_number]["pin"]:
        print("\nIncorrect Current PIN.")
        return

    # Enter new PIN
    new_pin = input("Enter New 4-Digit PIN : ").strip()

    # PIN length validation
    if len(new_pin) != 4 or not new_pin.isdigit():
        print("\nPIN must contain exactly 4 digits.")
        return

    # Same PIN validation
    if new_pin == current_pin:
        print("\nNew PIN cannot be the same as the current PIN.")
        return

    # Confirm PIN
    confirm_pin = input("Confirm New PIN : ").strip()

    if new_pin != confirm_pin:
        print("\nPIN confirmation does not match.")
        return

    # Save new PIN
    users[account_number]["pin"] = new_pin

    save_users(users)

    print("\n" + "=" * 40)
    print("      PIN CHANGED SUCCESSFULLY")
    print("=" * 40)
    print("Your ATM PIN has been updated.")
    print("=" * 40)

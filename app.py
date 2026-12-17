import os
import uuid
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, session, flash
from database.file_handler import (
    load_users,
    save_users,
    load_transactions,
    save_transactions,
    load_atm_cash,
    save_atm_cash
)
from config.settings import MAX_LOGIN_ATTEMPTS

app = Flask(__name__)
app.secret_key = "super_secret_key_for_atm_system"

# Track failed login attempts in memory
failed_attempts = {}

def get_current_user():
    if "account_number" not in session:
        return None
    users = load_users()
    return users.get(session["account_number"])

@app.route("/")
def index():
    if "account_number" in session:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login_route"))

@app.route("/login", methods=["GET", "POST"])
def login_route():
    if "account_number" in session:
        return redirect(url_for("dashboard"))
        
    if request.method == "POST":
        account_number = request.form.get("account_number", "").strip()
        pin = request.form.get("pin", "").strip()
        
        users = load_users()
        
        if account_number not in users:
            flash("Account number not found.", "error")
            return render_template("login.html")
            
        user = users[account_number]
        
        if user["status"] == "BLOCKED":
            flash("This account is blocked. Please contact the bank.", "error")
            return render_template("login.html")
            
        if user["pin"] == pin:
            # Reset attempts on successful login
            failed_attempts[account_number] = 0
            session["account_number"] = account_number
            flash(f"Welcome back, {user['name']}!", "success")
            return redirect(url_for("dashboard"))
        else:
            attempts = failed_attempts.get(account_number, 0) + 1
            failed_attempts[account_number] = attempts
            remaining = MAX_LOGIN_ATTEMPTS - attempts
            
            if remaining <= 0:
                user["status"] = "BLOCKED"
                save_users(users)
                flash("Maximum login attempts reached. Your account has been blocked.", "error")
                failed_attempts[account_number] = 0
            else:
                flash(f"Incorrect PIN. Remaining attempts: {remaining}", "error")
                
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    user = get_current_user()
    if not user:
        return redirect(url_for("login_route"))
    return render_template("dashboard.html", user=user)

@app.route("/balance")
def balance():
    user = get_current_user()
    if not user:
        return redirect(url_for("login_route"))
    return render_template("balance.html", user=user)

@app.route("/deposit", methods=["GET", "POST"])
def deposit():
    user = get_current_user()
    if not user:
        return redirect(url_for("login_route"))
        
    if request.method == "POST":
        amount_str = request.form.get("amount", "").strip()
        try:
            amount = float(amount_str)
            if amount <= 0:
                flash("Amount must be greater than zero.", "error")
                return render_template("deposit.html", user=user)
        except ValueError:
            flash("Invalid amount format.", "error")
            return render_template("deposit.html", user=user)
            
        users = load_users()
        users[user["account_number"]]["balance"] += amount
        save_users(users)
        
        # Save transaction
        tx_id = str(uuid.uuid4())[:8].upper()
        now_str = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        transactions = load_transactions()
        transaction = {
            "transaction_id": tx_id,
            "account_number": user["account_number"],
            "type": "DEPOSIT",
            "amount": amount,
            "balance": users[user["account_number"]]["balance"],
            "date": now_str
        }
        transactions.append(transaction)
        save_transactions(transactions)
        
        # Save receipt session info
        session["last_receipt"] = {
            "account_number": user["account_number"],
            "name": user["name"],
            "type": "DEPOSIT",
            "amount": f"{amount:.2f}",
            "balance": f"{users[user['account_number']]['balance']:.2f}",
            "date": now_str
        }
        flash("Deposit successful!", "success")
        return redirect(url_for("receipt"))
        
    return render_template("deposit.html", user=user)

@app.route("/withdraw", methods=["GET", "POST"])
def withdraw():
    user = get_current_user()
    if not user:
        return redirect(url_for("login_route"))
        
    if request.method == "POST":
        amount_str = request.form.get("amount", "").strip()
        try:
            amount = float(amount_str)
            if amount <= 0:
                flash("Amount must be greater than zero.", "error")
                return render_template("withdraw.html", user=user)
            if amount % 100 != 0:
                flash("Amount must be in multiples of ₹100.", "error")
                return render_template("withdraw.html", user=user)
        except ValueError:
            flash("Invalid amount format.", "error")
            return render_template("withdraw.html", user=user)
            
        users = load_users()
        user_balance = users[user["account_number"]]["balance"]
        
        if user_balance < amount:
            flash("Insufficient account balance.", "error")
            return render_template("withdraw.html", user=user)
            
        # Check ATM cash
        atm_cash = load_atm_cash()
        total_atm_cash = (
            atm_cash.get("100", 0) * 100 +
            atm_cash.get("200", 0) * 200 +
            atm_cash.get("500", 0) * 500 +
            atm_cash.get("2000", 0) * 2000
        )
        
        if total_atm_cash < amount:
            flash("ATM has insufficient cash to dispense.", "error")
            return render_template("withdraw.html", user=user)
            
        # Deduct notes
        remaining = amount
        temp_cash = atm_cash.copy()
        dispensed_notes = {}
        for note in [2000, 500, 200, 100]:
            key = str(note)
            dispensed_notes[key] = 0
            while remaining >= note and temp_cash.get(key, 0) > 0:
                temp_cash[key] -= 1
                remaining -= note
                dispensed_notes[key] += 1
                
        if remaining > 0:
            flash("ATM cannot dispense this exact combination of notes. Try another amount.", "error")
            return render_template("withdraw.html", user=user)
            
        # Save updated balance and ATM cash
        users[user["account_number"]]["balance"] -= amount
        save_users(users)
        save_atm_cash(temp_cash)
        
        # Save transaction
        tx_id = str(uuid.uuid4())[:8].upper()
        now_str = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        transactions = load_transactions()
        transaction = {
            "transaction_id": tx_id,
            "account_number": user["account_number"],
            "type": "WITHDRAW",
            "amount": amount,
            "balance": users[user["account_number"]]["balance"],
            "date": now_str
        }
        transactions.append(transaction)
        save_transactions(transactions)
        
        # Save receipt session info
        session["last_receipt"] = {
            "account_number": user["account_number"],
            "name": user["name"],
            "type": "WITHDRAW",
            "amount": f"{amount:.2f}",
            "balance": f"{users[user['account_number']]['balance']:.2f}",
            "date": now_str,
            "notes_dispensed": dispensed_notes
        }
        flash("Withdrawal successful!", "success")
        return redirect(url_for("receipt"))
        
    return render_template("withdraw.html", user=user)

@app.route("/transfer", methods=["GET", "POST"])
def transfer():
    user = get_current_user()
    if not user:
        return redirect(url_for("login_route"))
        
    if request.method == "POST":
        receiver_acc = request.form.get("receiver_account", "").strip()
        amount_str = request.form.get("amount", "").strip()
        
        try:
            amount = float(amount_str)
            if amount <= 0:
                flash("Amount must be greater than zero.", "error")
                return render_template("transfer.html", user=user)
        except ValueError:
            flash("Invalid amount format.", "error")
            return render_template("transfer.html", user=user)
            
        if receiver_acc == user["account_number"]:
            flash("You cannot transfer money to your own account.", "error")
            return render_template("transfer.html", user=user)
            
        users = load_users()
        
        if receiver_acc not in users:
            flash("Receiver account number not found.", "error")
            return render_template("transfer.html", user=user)
            
        if users[receiver_acc]["status"] == "BLOCKED":
            flash("Receiver account is blocked. Cannot transfer.", "error")
            return render_template("transfer.html", user=user)
            
        if users[user["account_number"]]["balance"] < amount:
            flash("Insufficient balance for transfer.", "error")
            return render_template("transfer.html", user=user)
            
        # Update balances
        users[user["account_number"]]["balance"] -= amount
        users[receiver_acc]["balance"] += amount
        save_users(users)
        
        # Save transactions
        tx_id_sender = str(uuid.uuid4())[:8].upper()
        tx_id_receiver = str(uuid.uuid4())[:8].upper()
        now_str = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        
        transactions = load_transactions()
        sender_tx = {
            "transaction_id": tx_id_sender,
            "account_number": user["account_number"],
            "type": f"TRANSFER TO {receiver_acc}",
            "amount": amount,
            "balance": users[user["account_number"]]["balance"],
            "date": now_str
        }
        receiver_tx = {
            "transaction_id": tx_id_receiver,
            "account_number": receiver_acc,
            "type": f"TRANSFER FROM {user['account_number']}",
            "amount": amount,
            "balance": users[receiver_acc]["balance"],
            "date": now_str
        }
        transactions.append(sender_tx)
        transactions.append(receiver_tx)
        save_transactions(transactions)
        
        # Save receipt info
        session["last_receipt"] = {
            "account_number": user["account_number"],
            "name": user["name"],
            "type": f"TRANSFER TO {receiver_acc}",
            "amount": f"{amount:.2f}",
            "balance": f"{users[user['account_number']]['balance']:.2f}",
            "date": now_str
        }
        flash("Transfer successful!", "success")
        return redirect(url_for("receipt"))
        
    return render_template("transfer.html", user=user)

@app.route("/pin_change", methods=["GET", "POST"])
def pin_change():
    user = get_current_user()
    if not user:
        return redirect(url_for("login_route"))
        
    if request.method == "POST":
        current_pin = request.form.get("current_pin", "").strip()
        new_pin = request.form.get("new_pin", "").strip()
        confirm_pin = request.form.get("confirm_pin", "").strip()
        
        if current_pin != user["pin"]:
            flash("Current PIN is incorrect.", "error")
            return render_template("pin_change.html")
            
        if len(new_pin) != 4 or not new_pin.isdigit():
            flash("New PIN must contain exactly 4 digits.", "error")
            return render_template("pin_change.html")
            
        if new_pin == current_pin:
            flash("New PIN cannot be the same as current PIN.", "error")
            return render_template("pin_change.html")
            
        if new_pin != confirm_pin:
            flash("New PIN and confirmation PIN do not match.", "error")
            return render_template("pin_change.html")
            
        users = load_users()
        users[user["account_number"]]["pin"] = new_pin
        save_users(users)
        
        flash("PIN changed successfully!", "success")
        return redirect(url_for("dashboard"))
        
    return render_template("pin_change.html")

@app.route("/statement")
def statement():
    user = get_current_user()
    if not user:
        return redirect(url_for("login_route"))
        
    transactions = load_transactions()
    user_txs = [tx for tx in transactions if tx["account_number"] == user["account_number"]]
    # Sort by date descending
    user_txs.reverse()
    return render_template("statement.html", transactions=user_txs)

@app.route("/receipt")
def receipt():
    user = get_current_user()
    if not user:
        return redirect(url_for("login_route"))
        
    receipt_info = session.get("last_receipt")
    if not receipt_info:
        flash("No recent transaction receipt found.", "error")
        return redirect(url_for("dashboard"))
        
    return render_template("receipt.html", receipt=receipt_info)

@app.route("/logout")
def logout():
    session.clear()
    flash("You have logged out successfully.", "success")
    return redirect(url_for("login_route"))

@app.route("/admin", methods=["GET", "POST"])
def admin_route():
    # Admin Panel cash and account management
    if request.method == "POST":
        action = request.form.get("action", "")
        
        if action == "refill_cash":
            try:
                n100 = int(request.form.get("n100", 0))
                n200 = int(request.form.get("n200", 0))
                n500 = int(request.form.get("n500", 0))
                n2000 = int(request.form.get("n2000", 0))
                
                if n100 < 0 or n200 < 0 or n500 < 0 or n2000 < 0:
                    flash("Note counts cannot be negative.", "error")
                else:
                    save_atm_cash({
                        "100": n100,
                        "200": n200,
                        "500": n500,
                        "2000": n2000
                    })
                    flash("ATM Cash inventory updated successfully!", "success")
            except ValueError:
                flash("Invalid number format for note counts.", "error")
                
        elif action == "toggle_status":
            account_number = request.form.get("account_number", "").strip()
            users = load_users()
            if account_number in users:
                current_status = users[account_number]["status"]
                new_status = "BLOCKED" if current_status == "ACTIVE" else "ACTIVE"
                users[account_number]["status"] = new_status
                save_users(users)
                flash(f"Account {account_number} status changed to {new_status}!", "success")
            else:
                flash("Account not found.", "error")
                
        return redirect(url_for("admin_route"))
        
    # GET method
    cash = load_atm_cash()
    users = load_users()
    total_cash = (
        cash.get("100", 0) * 100 +
        cash.get("200", 0) * 200 +
        cash.get("500", 0) * 500 +
        cash.get("2000", 0) * 2000
    )
    
    return render_template("admin.html", cash=cash, total_cash=total_cash, users=users)

if __name__ == "__main__":
    app.run(debug=True, port=5000)

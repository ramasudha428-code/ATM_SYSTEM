// =========================================
// validation.js
// Common Validation Functions
// =========================================

// Validate Account Number
function validateAccountNumber(accountNumber) {

    if (accountNumber === "") {
        alert("Account Number cannot be empty.");
        return false;
    }

    if (!/^\d+$/.test(accountNumber)) {
        alert("Account Number must contain only digits.");
        return false;
    }

    if (accountNumber.length < 8) {
        alert("Account Number must contain at least 8 digits.");
        return false;
    }

    return true;
}

// Validate PIN
function validatePin(pin) {

    if (pin === "") {
        alert("PIN cannot be empty.");
        return false;
    }

    if (!/^\d{4}$/.test(pin)) {
        alert("PIN must contain exactly 4 digits.");
        return false;
    }

    return true;
}

// Validate Amount
function validateAmount(amount) {

    if (amount === "") {
        alert("Amount cannot be empty.");
        return false;
    }

    if (isNaN(amount)) {
        alert("Amount must be numeric.");
        return false;
    }

    if (Number(amount) <= 0) {
        alert("Amount must be greater than zero.");
        return false;
    }

    return true;
}

// Validate Receiver Account
function validateReceiverAccount(sender, receiver) {

    if (receiver === "") {
        alert("Receiver Account Number cannot be empty.");
        return false;
    }

    if (!/^\d+$/.test(receiver)) {
        alert("Receiver Account Number must contain only digits.");
        return false;
    }

    if (sender === receiver) {
        alert("You cannot transfer money to your own account.");
        return false;
    }

    return true;
}

// Validate Confirm PIN
function validateConfirmPin(newPin, confirmPin) {

    if (newPin !== confirmPin) {
        alert("New PIN and Confirm PIN do not match.");
        return false;
    }

    return true;
}
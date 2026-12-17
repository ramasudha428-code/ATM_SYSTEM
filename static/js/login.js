// ================================
// ATM LOGIN VALIDATION
// ================================

document.addEventListener("DOMContentLoaded", function () {

    const form = document.querySelector("form");

    form.addEventListener("submit", function (event) {

        const account = document.getElementsByName("account_number")[0].value.trim();

        const pin = document.getElementsByName("pin")[0].value.trim();

        if (account === "") {
            alert("Please enter Account Number.");
            event.preventDefault();
            return;
        }

        if (!/^\d+$/.test(account)) {
            alert("Account Number must contain only digits.");
            event.preventDefault();
            return;
        }

        if (pin.length !== 4) {
            alert("PIN must be exactly 4 digits.");
            event.preventDefault();
            return;
        }

        if (!/^\d+$/.test(pin)) {
            alert("PIN must contain only numbers.");
            event.preventDefault();
        }

    });

});
// =========================================
// receipt.js
// Receipt Functions
// =========================================

// Print Receipt
function printReceipt() {

    window.print();

}

// Download Receipt
function downloadReceipt() {

    alert("Receipt download feature will be available soon.");

}

// Return to Dashboard
function goHome() {

    window.location.href = "/dashboard";

}

// Display Current Date and Time
function displayDateTime() {

    let now = new Date();

    let dateTime = now.toLocaleString();

    let element = document.getElementById("dateTime");

    if (element) {

        element.innerHTML = dateTime;

    }

}

// Run automatically when page loads
window.onload = function () {

    displayDateTime();

};
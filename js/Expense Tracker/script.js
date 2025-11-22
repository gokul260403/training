const nameInput = document.getElementById("name");
const amountInput = document.getElementById("amount");
const addButton = document.getElementById("add");
const totalDisplay = document.getElementById("total");
const balanceDisplay = document.getElementById("balance");
const ul = document.getElementById("ul");
const budgetInput = document.getElementById("budgetInput");
const setBudgetButton = document.getElementById("setBudget");

let totalExpense = 0;
let budget = 0;
let expenses = [];
 
window.addEventListener("load", () => {
    const savedExpenses = JSON.parse(localStorage.getItem("expenses"));
    const savedTotal = localStorage.getItem("totalExpense");
    const savedBudget = localStorage.getItem("budget");

    if (savedBudget) {
        budget = parseFloat(savedBudget);
        budgetInput.placeholder = `Current Budget: ₹${budget}`;
    }

    if (savedExpenses && savedExpenses.length > 0) {
        expenses = savedExpenses;
        totalExpense = parseFloat(savedTotal) || 0;
        renderList();
    }

    updateDisplay();
});

 
function updateDisplay() {
    totalDisplay.textContent = ` ₹${totalExpense}`;
    balanceDisplay.textContent = ` ₹${budget - totalExpense}`;
    budgetInput.placeholder = `Current Budget: ₹${budget}`;
}

 
function renderList() {
    const currentDate = new Date().toLocaleDateString('en-IN', {
  day: '2-digit',
  month: 'short',
  year: 'numeric'
});



    ul.innerHTML = "";
    expenses.forEach(item => {
        const li = document.createElement("li");
        li.className = "list-group-item";
        li.textContent = ` ${currentDate}-${item.name} - ₹${item.amount} `;
        ul.appendChild(li);
    });
}


setBudgetButton.addEventListener("click", () => {
    const enteredBudget = parseFloat(budgetInput.value);

    if (isNaN(enteredBudget) || enteredBudget <= 0) {
        alert("Please enter a valid amount to add to the budget!");
        return;
    }

    
    budget += enteredBudget;
    localStorage.setItem("budget", budget);

    updateDisplay();
    budgetInput.value = "";  
    alert(` Added ₹${enteredBudget} to your budget. New budget: ₹${budget}`);
});

 
addButton.addEventListener("click", function () {
    const itemName = nameInput.value.trim();
    const amountValue = parseFloat(amountInput.value);

    if (itemName === "" || isNaN(amountValue) || amountValue <= 0) {
        alert("Please enter a valid item name and amount!");
        return;
    }

    totalExpense += amountValue;
    const newExpense = { name: itemName, amount: amountValue };
    expenses.push(newExpense);

    
    localStorage.setItem("expenses", JSON.stringify(expenses));
    localStorage.setItem("totalExpense", totalExpense);

    updateDisplay();
    renderList();
 
    nameInput.value = "";
    amountInput.value = "";

    if (budget - totalExpense < 0) {
        alert(" You have exceeded your budget!");
    }
});

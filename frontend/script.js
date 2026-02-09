let menuData = [];
let cart = [];
let total = 0;

fetch("/menu")
  .then(res => res.json())
  .then(data => {
    menuData = data;
    displayMenu(menuData);
  });

function displayMenu(items) {
  const menu = document.getElementById("menu");
  menu.innerHTML = "";

  items.forEach(item => {
    menu.innerHTML += `
      <div class="card">
        <img src="/frontend/${item.image}">
        <h3>${item.name}</h3>
        <p>₹${item.price}</p>
        <button onclick="addToCart('${item.name}', ${item.price})">Add</button>
      </div>
    `;
  });
}

function searchFood() {
  const q = document.getElementById("search").value.toLowerCase();
  displayMenu(menuData.filter(i => i.name.toLowerCase().includes(q)));
}

function addToCart(name, price) {
  cart.push({name, price});
  total += price;
  updateCart();
}

function updateCart() {
  document.getElementById("cart").innerHTML =
    cart.map(i => `<li>${i.name} - ₹${i.price}</li>`).join("");
  document.getElementById("total").innerText = `Total: ₹${total}`;
}

function generateBill() {
  fetch("/bill", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({total})
  })
  .then(res => res.json())
  .then(data => {
    alert("Bill Generated\nTotal: ₹" + total);
    cart = [];
    total = 0;
    updateCart();
  });
}

// customerCart.js
var modal = document.getElementById("myModal");
var btn = document.getElementsByClassName("cm_button");
var span = document.getElementsByClassName("close")[0];
var quantityElement = document.querySelector(".cm_quantity");

var quantity = 0;
var menuPrice = 0; // Variable to store the initial menu price
var totalElement = document.getElementById("modalMenuPrice");

function openModal(menuName, menuPhotoUrl, initialMenuPrice, menuId) {
    modal.style.display = "block";

    var menuNameElement = document.getElementById("modalMenuName");
    menuNameElement.textContent = menuName;

    menuPrice = parseFloat(initialMenuPrice); // Parse the initial menu price to a float
    totalElement.textContent = (quantity * menuPrice).toFixed(2); // Set the initial total price

    var menuPhotoElement = document.getElementById("modalMenuPhoto");
    menuPhotoElement.src = menuPhotoUrl;

    var menuIdElement = document.getElementById("modalMenuId");
    menuIdElement.textContent = menuId;
    menu_Id = menuId

    updateQuantityElement();
}


function updateQuantityElement() {

    quantityElement.textContent = quantity;
    updateTotalPrice();
}

function updateTotalPrice() {
    var totalPrice = quantity * menuPrice;
    totalElement.textContent = totalPrice.toFixed(2);
    console.log(totalElement.textContent)
}


// Increase quantity when click plus button
document.querySelector(".cm_plus_minus button:nth-child(3)").addEventListener("click", function () {
    quantity++;
    updateQuantityElement();
    var action = this.getAttribute('data-action');
    console.log(action)

    var pricePerItem = menuPrice
    console.log(pricePerItem)
});

// Decrease quantity when click minus button
document.querySelector(".cm_plus_minus button:nth-child(1)").addEventListener("click", function () {
    if (quantity > 0) {
        quantity--;
        updateQuantityElement();
        var action = this.getAttribute('data-action');
        console.log(action)

        var pricePerItem = menuPrice
        console.log(pricePerItem)
    }
});

// Close modal when click span
span.onclick = function () {
    modal.style.display = "none";
    quantity = 0;
}

// Close modal when click window
window.onclick = function (event) {
    if (event.target == modal) {
        quantity = 0;
        modal.style.display = "none";
    }
}

var addToCartBtn = document.getElementsByClassName('cm_addTocart')

for (var i = 0; i < addToCartBtn.length; i++) {
    addToCartBtn[i].addEventListener('click', function () {
        var action = this.dataset.action
        var menuID = menu_Id
        var quantityOrder = quantity

        console.log('Menu ID:', menuID)
        console.log('Quantity Order:', quantityOrder)
        console.log('Action:', action)
        console.log('User:', user)

        // debugger;

        if (user == 'AnonymousUser') {
            console.log('Not logged in')
        }
        else {
            updateUserOrder(menuID, action, quantityOrder)
        }
    })
}


function updateUserOrder(menuID, action, quantityOrder) {
    console.log('User is logged in, sending data')

    var url = '/customerAddToCart/'

    fetch(url,
        {
            method: 'POST',
            headers:
            {
                'Content-Type': 'application/json',
                'X-CSRFToken': csrftoken,
            },
            body: JSON.stringify
                ({
                    'menuID': menuID,
                    'action': action,
                    'quantityOrder': quantityOrder,
                })
        })

        .then((reponse) => {
            return reponse.json()
        })

        .then((data) => {
            console.log('data:', data)
        })

        .catch(error => {
            console.error('Error:', error);
        });
}

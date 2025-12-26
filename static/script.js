function addProduct() {
    let id = document.getElementById("id").value;
    let name = document.getElementById("name").value;
    let quantity = document.getElementById("quantity").value;
    let price = document.getElementById("price").value;

    let xhr = new XMLHttpRequest();
    xhr.open("POST", "/add", true);
    xhr.setRequestHeader("Content-type", "application/x-www-form-urlencoded");

    xhr.send(
        "id=" + encodeURIComponent(id) +
        "&name=" + encodeURIComponent(name) +
        "&quantity=" + encodeURIComponent(quantity) +
        "&price=" + encodeURIComponent(price)
    );

    xhr.onload = function () {
        alert(this.responseText);
        loadProducts();
        clearProductFields();
    }
}

function updateProduct() {
    let id = document.getElementById("id").value;
    let name = document.getElementById("name").value;
    let quantity = document.getElementById("quantity").value;
    let price = document.getElementById("price").value;

    let xhr = new XMLHttpRequest();
    xhr.open("POST", "/update", true);
    xhr.setRequestHeader("Content-type", "application/x-www-form-urlencoded");

    xhr.send(
        "id=" + encodeURIComponent(id) +
        "&name=" + encodeURIComponent(name) +
        "&quantity=" + encodeURIComponent(quantity) +
        "&price=" + encodeURIComponent(price)
    );

    xhr.onload = function () {
        alert(this.responseText);
        document.getElementById("id").readOnly = false;
        clearProductFields();
        loadProducts();
    }
}

function editProduct(id, name, quantity, price) {
    document.getElementById("id").value = id;
    document.getElementById("name").value = name;
    document.getElementById("quantity").value = quantity;
    document.getElementById("price").value = price;
    document.getElementById("id").readOnly = true;
}

function deleteProduct(id) {
    let xhr = new XMLHttpRequest();
    xhr.open("POST", "/delete", true);
    xhr.setRequestHeader("Content-type", "application/x-www-form-urlencoded");
    xhr.send("id=" + encodeURIComponent(id));

    xhr.onload = function () {
        loadProducts();
    }
}

function sellProduct() {
    let pid = document.getElementById("sale_product_id").value;
    let qty = document.getElementById("sale_quantity").value;

    let xhr = new XMLHttpRequest();
    xhr.open("POST", "/sell", true);
    xhr.setRequestHeader("Content-type", "application/x-www-form-urlencoded");

    xhr.send(
        "product_id=" + encodeURIComponent(pid) +
        "&quantity=" + encodeURIComponent(qty)
    );

    xhr.onload = function () {
        alert(this.responseText);
        loadProducts();
        loadSales();
    }
}

function loadProducts() {
    let xhr = new XMLHttpRequest();
    xhr.open("GET", "/fetch", true);
    xhr.onload = function () {
        document.getElementById("data").innerHTML = this.responseText;
    }
    xhr.send();
}

function loadSales() {
    let xhr = new XMLHttpRequest();
    xhr.open("GET", "/sales", true);
    xhr.onload = function () {
        document.getElementById("sales_data").innerHTML = this.responseText;
    }
    xhr.send();
}

function clearProductFields() {
    document.getElementById("id").value = "";
    document.getElementById("name").value = "";
    document.getElementById("quantity").value = "";
    document.getElementById("price").value = "";
}

loadProducts();
loadSales();

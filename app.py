from flask import Flask, render_template, request
from db_config import get_connection

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/add", methods=["POST"])
def add_product():
    pid = request.form["id"]
    name = request.form["name"]
    qty = int(request.form["quantity"])
    price = float(request.form["price"])

    db = get_connection()
    cursor = db.cursor()

    # 🔴 CHECK DUPLICATE
    cursor.execute("SELECT id FROM products WHERE id=%s", (pid,))
    if cursor.fetchone():
        cursor.close()
        db.close()
        return "Product already exists in inventory"

    cursor.execute(
        "INSERT INTO products (id, name, quantity, price) VALUES (%s, %s, %s, %s)",
        (pid, name, qty, price)
    )
    db.commit()

    cursor.close()
    db.close()
    return "Product added successfully"


@app.route("/fetch")
def fetch_products():
    db = get_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM products")
    rows = cursor.fetchall()

    html = ""
    for r in rows:
        html += f"""
        <tr>
            <td>{r['id']}</td>
            <td>{r['name']}</td>
            <td>{r['quantity']}</td>
            <td>{r['price']}</td>
            <td>
                <button onclick="editProduct('{r['id']}', '{r['name']}', {r['quantity']}, {r['price']})">Edit</button>
                <button onclick="deleteProduct('{r['id']}')">Delete</button>
            </td>
        </tr>
        """
    cursor.close()
    db.close()
    return html


@app.route("/update", methods=["POST"])
def update_product():
    pid = request.form["id"]
    name = request.form["name"]
    qty = int(request.form["quantity"])
    price = float(request.form["price"])

    db = get_connection()
    cursor = db.cursor()

    cursor.execute("SELECT id FROM products WHERE id=%s", (pid,))
    if not cursor.fetchone():
        cursor.close()
        db.close()
        return "Item not in inventory list, can't update"

    cursor.execute(
        "UPDATE products SET name=%s, quantity=%s, price=%s WHERE id=%s",
        (name, qty, price, pid)
    )
    db.commit()

    cursor.close()
    db.close()
    return "Product updated successfully"


@app.route("/delete", methods=["POST"])
def delete_product():
    db = get_connection()
    cursor = db.cursor()
    cursor.execute("DELETE FROM products WHERE id=%s", (request.form["id"],))
    db.commit()
    cursor.close()
    db.close()
    return "deleted"


@app.route("/sell", methods=["POST"])
def sell_product():
    product_id = request.form["product_id"]
    qty_sold = int(request.form["quantity"])

    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT quantity FROM products WHERE id=%s", (product_id,))
    product = cursor.fetchone()

    if not product:
        return "Product not found"

    if product["quantity"] < qty_sold:
        return "Not enough stock"

    cursor.execute(
        "INSERT INTO sales (product_id, quantity_sold) VALUES (%s, %s)",
        (product_id, qty_sold)
    )

    cursor.execute(
        "UPDATE products SET quantity = quantity - %s WHERE id=%s",
        (qty_sold, product_id)
    )

    db.commit()
    cursor.close()
    db.close()
    return "Sale successful"


@app.route("/sales")
def fetch_sales():
    db = get_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM sales ORDER BY sale_date DESC")
    rows = cursor.fetchall()

    html = ""
    for r in rows:
        html += f"""
        <tr>
            <td>{r['id']}</td>
            <td>{r['product_id']}</td>
            <td>{r['quantity_sold']}</td>
            <td>{r['sale_date']}</td>
        </tr>
        """
    cursor.close()
    db.close()
    return html


if __name__ == "__main__":
    app.run(debug=True)

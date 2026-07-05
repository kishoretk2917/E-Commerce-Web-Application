from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "future_shop_secret"

# ----------------------------
# Products
# ----------------------------

products = [
    {
        "id": 1,
        "name": "Wireless Mouse",
        "price": 500,
        "image": "mouse.jpg"
    },
    {
        "id": 2,
        "name": "Keyboard",
        "price": 1000,
        "image": "keyboard.jpg"
    },
    {
        "id": 3,
        "name": "Headphones",
        "price": 1500,
        "image": "headphones.jpg"
    }
]

# ----------------------------
# Users (Temporary)
# ----------------------------

users = [
    {
        "username": "admin",
        "password": "1234"
    }
]

# ----------------------------
# Home
# ----------------------------

@app.route('/')
def home():
    return render_template("index.html")


# ----------------------------
# Products
# ----------------------------

@app.route('/products')
def product_page():
    return render_template("products.html", products=products)


# ----------------------------
# Add To Cart
# ----------------------------

@app.route('/add_to_cart/<int:product_id>')
def add_to_cart(product_id):

    if "cart" not in session:
        session["cart"] = []

    session["cart"].append(product_id)

    session.modified = True

    return redirect(url_for("product_page"))


# ----------------------------
# Cart
# ----------------------------

@app.route('/cart')
def cart():

    cart = session.get("cart", [])

    cart_products = []

    total = 0

    for item in cart:

        for product in products:

            if product["id"] == item:

                cart_products.append(product)

                total += product["price"]

    return render_template(
        "cart.html",
        cart=cart_products,
        total=total
    )


# ----------------------------
# Register
# ----------------------------

@app.route('/register', methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]

        password = request.form["password"]

        for user in users:

            if user["username"] == username:

                return "Username Already Exists"

        users.append({
            "username": username,
            "password": password
        })

        return redirect(url_for("login"))

    return render_template("register.html")


# ----------------------------
# Login
# ----------------------------

@app.route('/login', methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]

        password = request.form["password"]

        for user in users:

            if user["username"] == username and user["password"] == password:

                session["user"] = username

                return redirect(url_for("home"))

        return "Invalid Username or Password"

    return render_template("login.html")


# ----------------------------
# Logout
# ----------------------------

@app.route('/logout')
def logout():

    session.clear()

    return redirect(url_for("home"))


# ----------------------------
# Checkout
# ----------------------------

@app.route('/checkout', methods=["GET", "POST"])
def checkout():

    if request.method == "POST":

        session.pop("cart", None)

        return render_template("success.html")

    return render_template("checkout.html")


# ----------------------------
# Success
# ----------------------------

@app.route('/success')
def success():

    return render_template("success.html")


# ----------------------------
# Run
# ----------------------------

if __name__ == "__main__":
    app.run(debug=True)
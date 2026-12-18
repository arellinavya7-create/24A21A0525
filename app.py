from flask import flask, jsonify
import os

app = flask(__name__)

# Grocery products
products = [
   {"id": 1, "name": "Rice", "price": 60},
   {"id": 2, "name": "Milk", "price": 30},
   {"id": 3, "name": "Sugar", "price": 45},
   {"id": 4, "name": "Tomatoes", "price":40},
   {"id": 5, "name": "Potatoes", "price": 35},
]

cart = []
orders = []

# Home page
@app.route("/Products")
def home():
     return """
     <h1>ONLINE GROCERY DELIVERT</h1>
     <h2>Welcome to Grocery Store</h2>
     <p>Python Flask Cloud Application<p>
     <a href="/Products">View Products</a><br><br>
     <a href="/">View Products</a><br><br>
      <a href="/Cart">View Cart</a><br><br>
    """
# View Products
@app.rout("/Products")
def view_Products():
  return  jsonify(Products)

# Add rice to Cart
@app.route("/Cart")
def add_cart():
   cart.append(Products[0])
     return  jsonify({
      "message": "Rice added to cart",
        "cart": cart
   })
# place order
@app.route("/orders")  
def place_order():
  
    if not cart:
     return jsonify({"message": "Cart is empty"}) 
     total = su,(item["price"] for item in cart)
  order = {
         "order_id": len(orders) +1,
         "total": total,
         "status": "Order Confirmied"
}
    orders.append(order)
    cart.clear()
return jsonify(order)

# Run application 
if__name__"__main__":
   app.run(
      host="0.0.0.0",
      port=int(os.environ.get("PORT", 5000))
)
    


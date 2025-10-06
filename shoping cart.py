# shopping_cart.py

# Predefined products list
products = [
    {"id": 1, "name": "Laptop", "price": 45000},
    {"id": 2, "name": "Smartphone", "price": 15000},
    {"id": 3, "name": "Headphones", "price": 2000},
    {"id": 4, "name": "Keyboard", "price": 1200},
    {"id": 5, "name": "Mouse", "price": 800},
    {"id": 6, "name": "Charger", "price": 500},
    {"id": 7, "name": "USB Cable", "price": 300},
    {"id": 8, "name": "Backpack", "price": 2500}
]

# Initialize empty cart
cart = []

# Function to view all products
def view_products(products):
    print("\n--- Available Products ---")
    print(f"{'ID':<5}{'Name':<15}{'Price':<10}")
    for product in products:
        print(f"{product['id']:<5}{product['name']:<15}{product['price']:<10}")
    print()

# Function to add a product to the cart
def add_to_cart(products, cart, product_id, quantity):
    if len(cart) >= 8:
        print("❌ Cart limit reached. Cannot add more than 8 items.")
        return

    # Find product by ID
    product = next((item for item in products if item["id"] == product_id), None)
    if product:
        # Check if already in cart
        cart_item = next((item for item in cart if item["id"] == product_id), None)
        if cart_item:
            cart_item["quantity"] += quantity
        else:
            cart.append({"id": product["id"], "name": product["name"], "price": product["price"], "quantity": quantity})
        print(f"✅ Added {quantity} x {product['name']} to cart.")
    else:
        print("❌ Product ID not found.")

# Function to view cart
def view_cart(cart):
    if not cart:
        print("\n🛒 Your cart is empty.\n")
        return

    print("\n--- Your Cart ---")
    print(f"{'ID':<5}{'Name':<15}{'Price':<10}{'Qty':<5}{'Subtotal':<10}")
    total = 0
    for item in cart:
        subtotal = item["price"] * item["quantity"]
        total += subtotal
        print(f"{item['id']:<5}{item['name']:<15}{item['price']:<10}{item['quantity']:<5}{subtotal:<10}")
    print(f"\nTotal Amount: {total}\n")

# Function to update cart quantity
def update_cart(cart, product_id, quantity):
    cart_item = next((item for item in cart if item["id"] == product_id), None)
    if cart_item:
        cart_item["quantity"] = quantity
        print(f"✅ Updated {cart_item['name']} quantity to {quantity}.")
    else:
        print("❌ Item not found in cart.")

# Function to remove item from cart
def remove_from_cart(cart, product_id):
    cart_item = next((item for item in cart if item["id"] == product_id), None)
    if cart_item:
        cart.remove(cart_item)
        print(f"✅ Removed {cart_item['name']} from cart.")
    else:
        print("❌ Item not found in cart.")

# Function to checkout
def checkout(cart):
    if not cart:
        print("🛒 Your cart is empty.")
        return
    print("\n--- Checkout ---")
    view_cart(cart)
    cart.clear()
    print("✅ Thank you for your purchase! Your cart is now empty.\n")

# Function to display menu
def menu():
    while True:
        print("===== Shopping Cart =====")
        print("1. View Products")
        print("2. Add to Cart")
        print("3. View Cart")
        print("4. Update Cart")
        print("5. Remove from Cart")
        print("6. Checkout")
        print("7. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            view_products(products)
        elif choice == '2':
            try:
                product_id = int(input("Enter Product ID to add: "))
                quantity = int(input("Enter Quantity: "))
                if quantity < 1:
                    print("❌ Quantity must be at least 1.")
                    continue
                add_to_cart(products, cart, product_id, quantity)
            except ValueError:
                print("❌ Please enter valid numbers.")
        elif choice == '3':
            view_cart(cart)
        elif choice == '4':
            try:
                product_id = int(input("Enter Product ID to update: "))
                quantity = int(input("Enter new Quantity: "))
                if quantity < 1:
                    print("❌ Quantity must be at least 1.")
                    continue
                update_cart(cart, product_id, quantity)
            except ValueError:
                print("❌ Please enter valid numbers.")
        elif choice == '5':
            try:
                product_id = int(input("Enter Product ID to remove: "))
                remove_from_cart(cart, product_id)
            except ValueError:
                print("❌ Please enter valid numbers.")
        elif choice == '6':
            checkout(cart)
        elif choice == '7':
            print("👋 Exiting program. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please try again.")

# Run the shopping cart application
if __name__ == "__main__":
    menu()

from connection import get_db
import matplotlib.pyplot as plt

db = get_db()
products = db["products"]
orders = db["orders"]

def add_product():
    name = input("Enter product name: ")
    price = int(input("Enter product price: "))
    stock = int(input("Enter product stock: "))
    products.insert_one({"name": name, "price": price, "stock": stock})
    print("Product added successfully!")

def place_order():
    orderId = input("Enter Order ID: ")
    user = input("Enter customer name: ")
    product_name = input("Enter product name: ")
    quantity = int(input("Enter quantity: "))
    product = products.find_one({"name": product_name})
    if product:
        price = product["price"]
        orders.insert_one({
            "orderId": orderId,
            "user": user,
            "products": [{"name": product_name, "quantity": quantity, "price": price}],
            "total": quantity * price,
            "status": "Pending"
        })
        print("Order placed successfully!")
    else:
        print("Product not found!")

def view_orders():
    for o in orders.find():
        print(f"OrderID: {o['orderId']}, User: {o['user']}, Total: {o['total']}, Status: {o['status']}")

def show_analytics():
    # Product stock levels
    products_list = list(products.find())
    if products_list:
        names = [p["name"] for p in products_list]
        stocks = [p["stock"] for p in products_list]
        plt.bar(names, stocks, color="skyblue")
        plt.xlabel("Products")
        plt.ylabel("Stock Quantity")
        plt.title("Inventory Stock Levels")
        plt.show()

    # Order totals
    orders_list = list(orders.find())
    if orders_list:
        order_ids = [o["orderId"] for o in orders_list]
        totals = [o["total"] for o in orders_list]
        plt.plot(order_ids, totals, marker="o", linestyle="--", color="green")
        plt.xlabel("Order ID")
        plt.ylabel("Order Total")
        plt.title("Order Totals by Order ID")
        plt.show()

        # Order status distribution
        status_counts = {}
        for o in orders_list:
            status_counts[o["status"]] = status_counts.get(o["status"], 0) + 1
        plt.pie(status_counts.values(), labels=status_counts.keys(), autopct="%1.1f%%")
        plt.title("Order Status Distribution")
        plt.show()

def menu():
    while True:
        print("\nMenu:")
        print("1. Add Product")
        print("2. Place Order")
        print("3. View Orders")
        print("4. Show Analytics")
        print("5. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            add_product()
        elif choice == "2":
            place_order()
        elif choice == "3":
            view_orders()
        elif choice == "4":
            show_analytics()
        elif choice == "5":
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    menu()
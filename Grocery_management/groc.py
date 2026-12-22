
from collections import deque
import time

# DATA STRUCTURES
products = {}              # Dictionary
product_codes = set()      # Set
orders = deque()           # Queue
history = []               # Stack
categories = {}            # Tree


# 1. ADD PRODUCT
def add_product():
    code = input("Enter Product Code: ")

    if code in product_codes:
        print("Product code already exists!")
        return

    name = input("Enter Product Name: ")
    quantity = int(input("Enter Quantity: "))
    category = input("Enter Category: ")

    products[code] = {
        "name": name,
        "quantity": quantity,
        "category": category
    }

    product_codes.add(code)

    if category not in categories:
        categories[category] = {}

    categories[category][code] = name

    print("Product added successfully!")


# 2. DISPLAY ALL PRODUCTS
def display_products():
    if not products:
        print("No products available!")
        return

    print("\n----- PRODUCT LIST -----")

    for code, details in products.items():
        print("Code:", code)
        print("Name:", details["name"])
        print("Quantity:", details["quantity"])
        print("Category:", details["category"])
        print("----------------------")


# 3. SEARCH PRODUCT
def search_product():
    code = input("Enter Product Code: ")

    if code in products:
        history.append(code)

        p = products[code]

        print("\nProduct Found!")
        print("Code:", code)
        print("Name:", p["name"])
        print("Quantity:", p["quantity"])
        print("Category:", p["category"])
    else:
        print("Product not found!")


# 4. ADD CUSTOMER ORDER
def add_order():
    code = input("Enter Product Code: ")

    if code not in products:
        print("Product not found!")
        return

    quantity = int(input("Enter Order Quantity: "))

    if quantity <= 0:
        print("Enter a valid quantity!")
        return

    if quantity > products[code]["quantity"]:
        print("Insufficient stock!")
        return

    orders.append((code, quantity))

    print("Order added successfully!")


# 5. PROCESS CUSTOMER ORDER
def process_order():
    if not orders:
        print("No pending orders!")
        return

    code, quantity = orders.popleft()

    if quantity <= products[code]["quantity"]:
        products[code]["quantity"] -= quantity

        print("Order processed successfully!")
        print("Product:", products[code]["name"])
        print("Quantity:", quantity)
    else:
        print("Insufficient stock!")


# 6. VIEW CUSTOMER ORDERS
def view_orders():
    if not orders:
        print("No pending orders!")
        return

    print("\nPending Orders:")

    for code, quantity in orders:
        print(products[code]["name"], "- Quantity:", quantity)


# 7. VIEW BROWSING HISTORY
def view_history():
    if not history:
        print("No browsing history!")
        return

    print("\nBrowsing History:")

    for code in reversed(history):
        print(products[code]["name"])


# 8. GO BACK TO PREVIOUS PRODUCT
def previous_product():
    if len(history) < 2:
        print("No previous product available!")
        return

    history.pop()
    code = history[-1]

    print("\nPrevious Product:")
    print("Code:", code)
    print("Name:", products[code]["name"])
    print("Quantity:", products[code]["quantity"])


# 9. LINKED LIST
class Node:
    def __init__(self, name):
        self.name = name
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def add(self, name):
        new_node = Node(name)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head

            while temp.next:
                temp = temp.next

            temp.next = new_node

    def display(self):
        temp = self.head

        while temp:
            print(temp.name, end=" -> ")
            temp = temp.next

        print("None")


def display_linked_list():
    linked = LinkedList()

    for p in products.values():
        linked.add(p["name"])

    print("\nProduct Linked List:")
    linked.display()


# 10. DISPLAY CATEGORY TREE
def display_categories():
    if not categories:
        print("No categories available!")
        return

    print("\n----- CATEGORY TREE -----")

    for category, items in categories.items():
        print(category)

        for code, name in items.items():
            print("  |--", name, "(", code, ")")


# 11. PERFORMANCE TEST - 10,000 RECORDS
def performance_test():
    test_products = {}

    for i in range(10000):
        code = "P" + str(i)
        test_products[code] = "Product " + str(i)

    search_code = "P9999"

    # Dictionary search
    start = time.perf_counter()

    for i in range(1000):
        result = test_products.get(search_code)

    dictionary_time = time.perf_counter() - start

    # Linear search
    start = time.perf_counter()

    for i in range(1000):
        result = None

        for code, name in test_products.items():
            if code == search_code:
                result = name
                break

    linear_time = time.perf_counter() - start

    print("\nPerformance Test")
    print("Total Products:", len(test_products))
    print("Search Result:", result)
    print("Dictionary Search Time:", dictionary_time)
    print("Linear Search Time:", linear_time)


# MAIN MENU
while True:

    print("\n===== GROCERY SHOP STOCK AND ORDER SYSTEM =====")
    print("1. Add Product")
    print("2. Display All Products")
    print("3. Search Product")
    print("4. Add Customer Order")
    print("5. Process Customer Order")
    print("6. View Customer Orders")
    print("7. View Browsing History")
    print("8. Go Back to Previous Product")
    print("9. Display Products Using Linked List")
    print("10. Display Category Tree")
    print("11. Test 10,000 Records")
    print("12. Exit")

    choice = input("\nEnter Your Choice: ")

    if choice == "1":
        add_product()

    elif choice == "2":
        display_products()

    elif choice == "3":
        search_product()

    elif choice == "4":
        add_order()

    elif choice == "5":
        process_order()

    elif choice == "6":
        view_orders()

    elif choice == "7":
        view_history()

    elif choice == "8":
        previous_product()

    elif choice == "9":
        display_linked_list()

    elif choice == "10":
        display_categories()

    elif choice == "11":
        performance_test()

    elif choice == "12":
        print("Thank you for using Grocery Shop System!")
        break

    else:
        print("Invalid choice! Please try again.")

# Name: Adarsh Srivastava
# Roll No: 2511127
# Assignment: Part 2 - Restaurant System

menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

print("\n===== MENU =====")

categories = ["Starters", "Mains", "Desserts"]

for category in categories:
    print(f"\n===== {category} =====")

    for item, details in menu.items():
        if details["category"] == category:
            status = "Available" if details["available"] else "Unavailable"
            print(f"{item} ₹{details['price']} [{status}]")

# 👇 IMPORTANT: no space before this
print("\n===== MENU ANALYSIS =====")

total_items = len(menu)
print("Total items:", total_items)

available_items = sum(1 for item in menu.values() if item["available"])
print("Available items:", available_items)

most_expensive = max(menu.items(), key=lambda x: x[1]["price"])
print("Most expensive:", most_expensive[0], "-", most_expensive[1]["price"])

print("\nItems under ₹150:")
for item, details in menu.items():
    if details["price"] < 150:
        print(item, "-", details["price"])
     
print("\n===== INVENTORY =====")

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

# Print stock status
for item, details in inventory.items():
    stock = details["stock"]
    reorder = details["reorder_level"]

    if stock <= reorder:
        status = "LOW STOCK"
    else:
        status = "OK"

    print(item, "→ Stock:", stock, "(", status, ")")

# Items needing reorder
print("\nItems needing reorder:")

for item, details in inventory.items():
    if details["stock"] <= details["reorder_level"]:
        print(item)

# Count low stock items
low_stock_count = 0

for details in inventory.values():
    if details["stock"] <= details["reorder_level"]:
        low_stock_count += 1

print("\nTotal low stock items:", low_stock_count) 


print("\n===== SALES LOG =====")

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
}
total_orders = 0

for date, orders in sales_log.items():
    total_orders += len(orders)

print("Total Orders:", total_orders) 
total_revenue = 0

for date, orders in sales_log.items():
    for order in orders:
        total_revenue += order["total"]

print("Total Revenue:", total_revenue)
item_count = {}

for date, orders in sales_log.items():
    for order in orders:
        for item in order["items"]:
            if item in item_count:
                item_count[item] += 1
            else:
                item_count[item] = 1

# Find most ordered
most_ordered = max(item_count, key=item_count.get)

print("Most Ordered Item:", most_ordered)
# ---------------- TASK 2: CART ----------------

print("\n===== CART OPERATIONS =====")

cart = []

# Add item to cart
def add_to_cart(item_name, quantity):
    if item_name not in menu:
        print(item_name, "not in menu")
        return

    if not menu[item_name]["available"]:
        print(item_name, "is unavailable")
        return

    # check if already in cart
    for item in cart:
        if item["item"] == item_name:
            item["quantity"] += quantity
            print(item_name, "quantity updated")
            return

    # add new item
    cart.append({
        "item": item_name,
        "quantity": quantity,
        "price": menu[item_name]["price"]
    })

    print(item_name, "added to cart")


# Remove item
def remove_from_cart(item_name):
    for item in cart:
        if item["item"] == item_name:
            cart.remove(item)
            print(item_name, "removed")
            return

    print(item_name, "not in cart")


# Update quantity
def update_quantity(item_name, quantity):
    for item in cart:
        if item["item"] == item_name:
            item["quantity"] = quantity
            print(item_name, "quantity updated")
            return

    print(item_name, "not in cart")


# ---------------- SIMULATION ----------------

print("\n--- Simulation ---")

add_to_cart("Paneer Tikka", 2)
print(cart)

add_to_cart("Gulab Jamun", 1)
print(cart)

add_to_cart("Paneer Tikka", 1)
print(cart)

add_to_cart("Mystery Burger", 1)
print(cart)

add_to_cart("Chicken Wings", 1)
print(cart)

remove_from_cart("Gulab Jamun")
print(cart)


# ---------------- ORDER SUMMARY ----------------

print("\n===== ORDER SUMMARY =====")

subtotal = 0

for item in cart:
    total_price = item["quantity"] * item["price"]
    subtotal += total_price
    print(item["item"], "x", item["quantity"], "₹", total_price)

gst = subtotal * 0.05
total = subtotal + gst

print("\nSubtotal:", subtotal)
print("GST (5%):", round(gst, 2))
print("Total Payable:", round(total, 2))
# ---------------- TASK 3: DEEP COPY INVENTORY ----------------

print("\n===== INVENTORY TRACKER =====")

import copy

# Step 1: Deep copy
inventory_backup = copy.deepcopy(inventory)

# Change one value (to show difference)
inventory["Paneer Tikka"]["stock"] -= 2

print("\nOriginal Inventory (modified):")
print(inventory["Paneer Tikka"])

print("Backup Inventory (unchanged):")
print(inventory_backup["Paneer Tikka"])

# Restore inventory
inventory = copy.deepcopy(inventory_backup)

print("\nInventory restored")

# Step 2: Deduct from cart
print("\n--- Deducting stock based on cart ---")

for item in cart:
    name = item["item"]
    qty = item["quantity"]

    if name in inventory:
        stock = inventory[name]["stock"]

        if stock >= qty:
            inventory[name]["stock"] -= qty
        else:
            print(name, "has limited stock. Deducting only available.")
            inventory[name]["stock"] = 0

# Step 3: Reorder alert
print("\n--- Reorder Alerts ---")

for name, details in inventory.items():
    if details["stock"] <= details["reorder_level"]:
        print("Reorder Alert:", name, "- Only", details["stock"], "left")

# Step 4: Final print
print("\nFinal Inventory:")
print(inventory)

print("\nBackup Inventory:")
print(inventory_backup)
# ---------------- TASK 4: DAILY SALES ANALYSIS ----------------

print("\n===== DAILY SALES ANALYSIS =====")

# 1. Revenue per day
print("\nRevenue per day:")

daily_revenue = {}

for date, orders in sales_log.items():
    total = 0
    for order in orders:
        total += order["total"]
    daily_revenue[date] = total
    print(date, "→", total)

# 2. Best selling day
best_day = max(daily_revenue, key=daily_revenue.get)
print("\nBest Selling Day:", best_day)

# 3. Most ordered item
item_count = {}

for date, orders in sales_log.items():
    for order in orders:
        for item in order["items"]:
            if item in item_count:
                item_count[item] += 1
            else:
                item_count[item] = 1

most_item = max(item_count, key=item_count.get)
print("Most Ordered Item:", most_item)

# 4. Add new day
sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"], "total": 260.0},
]

print("\nAfter adding new day:")

for date, orders in sales_log.items():
    total = sum(order["total"] for order in orders)
    print(date, "→", total)

best_day = max(sales_log, key=lambda d: sum(order["total"] for order in sales_log[d]))
print("Updated Best Day:", best_day)

# 5. Numbered orders
print("\nAll Orders:")

count = 1

for date, orders in sales_log.items():
    for order in orders:
        print(count, ".", f"[{date}] Order #{order['order_id']} - ₹{order['total']} - Items:", ", ".join(order["items"]))
        count += 1
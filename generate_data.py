

import random
import pandas as pd
from faker import Faker

fake = Faker("en_US")

TOTAL_VEHICLES = 25000
TOTAL_CUSTOMERS = 5000
TOTAL_SUPPLIERS = 100
TOTAL_SALES = 20000

products = [
    "Toyota Camry",
    "Toyota Corolla",
    "Toyota Land Cruiser",
    "Toyota Hilux",
    "Hyundai Sonata",
    "Hyundai Tucson",
    "Hyundai Elantra",
    "Kia Sportage",
    "Kia K5",
    "Nissan Altima",
    "Nissan Patrol",
    "Nissan X-Trail",
    "Honda Accord",
    "Honda Civic",
    "Ford Territory"
]

price_ranges = {
    "Toyota Camry": (90000, 140000),
    "Toyota Corolla": (70000, 110000),
    "Toyota Land Cruiser": (220000, 400000),
    "Toyota Hilux": (100000, 180000),
    "Hyundai Sonata": (85000, 130000),
    "Hyundai Tucson": (90000, 150000),
    "Hyundai Elantra": (65000, 100000),
    "Kia Sportage": (85000, 140000),
    "Kia K5": (90000, 145000),
    "Nissan Altima": (85000, 130000),
    "Nissan Patrol": (200000, 380000),
    "Nissan X-Trail": (100000, 160000),
    "Honda Accord": (100000, 160000),
    "Honda Civic": (80000, 120000),
    "Ford Territory": (90000, 150000)
}

vehicles = []

for i in range(TOTAL_VEHICLES):
    vehicle_id = i + 1
    product = random.choice(products)
    min_price, max_price = price_ranges[product]
    price = random.randint(min_price, max_price)
    cost_price = random.randint(int(price * 0.75), int(price * 0.90))

    car = {
        "vehicle_id": vehicle_id,
        "product_name": product,
        "selling_price": price,
        "cost_price": cost_price,
        "model_year": random.randint(2020, 2025)
    }

    vehicles.append(car)

df = pd.DataFrame(vehicles)
df.to_csv("data/vehicles.csv", index=False)

print("Total Vehicles:", len(vehicles))

cities = [
    "Jeddah", "Riyadh", "Makkah", "Madinah",
    "Dammam", "Khobar", "Taif", "Abha"
]

customers = []

for i in range(TOTAL_CUSTOMERS):
    customers.append({
        "customer_id": i + 1,
        "customer_name": fake.name(),
        "city": random.choice(cities),
        "customer_type": random.choice(["Individual", "Corporate"]),
        "registration_date": fake.date_between(
            start_date=pd.Timestamp("2022-01-01").date(),
            end_date=pd.Timestamp("2025-12-31").date()
        )
    })

customers_df = pd.DataFrame(customers)
customers_df.to_csv("data/customers.csv", index=False)

print("Total Customers:", len(customers))

brands = ["Toyota", "Hyundai", "Kia", "Nissan", "Honda", "Ford"]

suppliers = []

for i in range(TOTAL_SUPPLIERS):
    suppliers.append({
        "supplier_id": i + 1,
        "supplier_name": fake.company(),
        "brand": random.choice(brands),
        "city": random.choice(cities),
        "phone": fake.phone_number(),
        "email": fake.company_email()
    })

suppliers_df = pd.DataFrame(suppliers)
suppliers_df.to_csv("data/suppliers.csv", index=False)

print("Total Suppliers:", len(suppliers))

branches = []

for i, city in enumerate(cities):
    branches.append({
        "branch_id": i + 1,
        "branch_name": city + " Branch",
        "city": city,
        "manager_name": fake.name()
    })

branches_df = pd.DataFrame(branches)
branches_df.to_csv("data/branches.csv", index=False)

print("Total Branches:", len(branches))

suppliers_by_brand = {}

for supplier in suppliers:
    suppliers_by_brand.setdefault(supplier["brand"], []).append(supplier)

purchases = []

for vehicle in vehicles:
    brand = vehicle["product_name"].split()[0]
    selected_supplier = random.choice(suppliers_by_brand[brand])
    selected_branch = random.choice(branches)

    purchase = {
        "purchase_id": vehicle["vehicle_id"],
        "vehicle_id": vehicle["vehicle_id"],
        "supplier_id": selected_supplier["supplier_id"],
        "branch_id": selected_branch["branch_id"],
        "purchase_date": fake.date_between(
            start_date=pd.Timestamp("2024-01-01").date(),
            end_date=pd.Timestamp("2025-12-31").date()
        ),
        "purchase_price": vehicle["cost_price"]
    }

    purchases.append(purchase)

purchases_df = pd.DataFrame(purchases)
purchases_df.to_csv("data/purchases.csv", index=False)

print("Total Purchases:", len(purchases))

purchases_lookup = {
    p["vehicle_id"]: p for p in purchases
}

sales = []

for vehicle in random.sample(vehicles, TOTAL_SALES):
    purchase = purchases_lookup[vehicle["vehicle_id"]]

    sale_date = fake.date_between(
        start_date=purchase["purchase_date"],
        end_date=pd.Timestamp("2025-12-31").date()
    )

    selected_customer = random.choice([
        customer for customer in customers
        if customer["registration_date"] <= sale_date
    ])

    actual_sale_price = random.randint(
        int(vehicle["cost_price"] * 1.05),
        vehicle["selling_price"]
    )

    profit = actual_sale_price - purchase["purchase_price"]

    sales.append({
        "sale_id": vehicle["vehicle_id"],
        "vehicle_id": vehicle["vehicle_id"],
        "customer_id": selected_customer["customer_id"],
        "branch_id": purchase["branch_id"],
        "sale_date": sale_date,
        "selling_price": actual_sale_price,
        "profit": profit
    })

sales_df = pd.DataFrame(sales)
sales_df.to_csv("data/sales.csv", index=False)

print("Total Sales:", len(sales))

sales_lookup = {
    s["vehicle_id"]: s for s in sales
}

inventory = []

for vehicle in vehicles:
    purchase = purchases_lookup[vehicle["vehicle_id"]]
    sale = sales_lookup.get(vehicle["vehicle_id"])

    if sale:
        status = "Sold"
        sale_date = sale["sale_date"]
        end_date = sale_date
    else:
        status = "Available"
        sale_date = None
        end_date = pd.Timestamp("2025-12-31").date()

    days_in_stock = (end_date - purchase["purchase_date"]).days

    inventory.append({
        "inventory_id": vehicle["vehicle_id"],
        "vehicle_id": vehicle["vehicle_id"],
        "branch_id": purchase["branch_id"],
        "stock_date": purchase["purchase_date"],
        "status": status,
        "sale_date": sale_date,
        "days_in_stock": days_in_stock
    })

inventory_df = pd.DataFrame(inventory)
inventory_df.to_csv("data/inventory.csv", index=False)

inventory_movements = []

for vehicle in vehicles:
    purchase = purchases_lookup[vehicle["vehicle_id"]]

    inventory_movements.append({
        "movement_id": len(inventory_movements) + 1,
        "vehicle_id": vehicle["vehicle_id"],
        "branch_id": purchase["branch_id"],
        "movement_type": "IN",
        "movement_date": purchase["purchase_date"]
    })

    sale = sales_lookup.get(vehicle["vehicle_id"])

    if sale:
        inventory_movements.append({
            "movement_id": len(inventory_movements) + 1,
            "vehicle_id": vehicle["vehicle_id"],
            "branch_id": sale["branch_id"],
            "movement_type": "OUT",
            "movement_date": sale["sale_date"]
        })

inventory_movements_df = pd.DataFrame(inventory_movements)
inventory_movements_df.to_csv("data/inventory_movements.csv", index=False)

print("Total Inventory:", len(inventory_df))
print(inventory_df["status"].value_counts())

print("Total Inventory Movements:", len(inventory_movements_df))
print(inventory_movements_df["movement_type"].value_counts())

print("\nData Verification:")
print("Unique Vehicles:", len({v["vehicle_id"] for v in vehicles}))
print("Unique Sales Vehicles:", sales_df["vehicle_id"].nunique())
print("Missing Sales Values:", sales_df.isnull().sum().sum())
print("Positive Profits:", (sales_df["profit"] > 0).all())

print("\nSales Logic Verification:")
print("Duplicate Sales:", len(sales) - len(sales_lookup))
print("Invalid Sale Dates:", sum(
    1 for s in sales
    if s["sale_date"] < purchases_lookup[s["vehicle_id"]]["purchase_date"]
))

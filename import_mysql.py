
import csv
import mysql.connector
from pathlib import Path

project = Path(__file__).parent
data_folder = project / "data"

files = [
    ("suppliers.csv", "Suppliers"),
    ("branches.csv", "Branches"),
    ("customers.csv", "Customers"),
    ("purchases.csv", "Purchases"),
    ("sales.csv", "Sales"),
    ("inventory.csv", "Inventory"),
    ("inventory_movements.csv", "Inventory_Movements")
]

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    database="Advanced_Sales_Analytics"
)

cursor = connection.cursor()

aliases = {"phone": "contact_number"}

try:
    cursor.execute("SET FOREIGN_KEY_CHECKS = 0")

    for filename, table in files:
        cursor.execute(f"SELECT COUNT(*) FROM `{table}`")
        existing = cursor.fetchone()[0]

        if existing > 0:
            raise Exception(f"{table} already has {existing} rows. Stopping.")

        with open(data_folder / filename, encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            csv_columns = reader.fieldnames

            cursor.execute(f"SHOW COLUMNS FROM `{table}`")
            db_columns = [row[0] for row in cursor.fetchall()]
            db_map = {c.lower(): c for c in db_columns}

            column_mapping = {}

            for col in csv_columns:
                target = aliases.get(col.lower(), col)

                if target.lower() not in db_map:
                    cursor.execute(
                        f"ALTER TABLE `{table}` ADD COLUMN `{target}` TEXT NULL"
                    )
                    db_map[target.lower()] = target

                if target.lower() == "contact_number":
                    cursor.execute(
                        f"ALTER TABLE `{table}` "
                        "MODIFY COLUMN `contact_number` VARCHAR(100)"
                    )

                column_mapping[col] = db_map[target.lower()]

            columns = list(column_mapping.values())

            sql = (
                f"INSERT INTO `{table}` "
                f"({', '.join(f'`{c}`' for c in columns)}) "
                f"VALUES ({', '.join(['%s'] * len(columns))})"
            )

            batch = []
            total = 0

            for row in reader:
                batch.append(tuple(
                    row[col] if row[col] != "" else None
                    for col in csv_columns
                ))

                if len(batch) == 500:
                    cursor.executemany(sql, batch)
                    total += len(batch)
                    batch.clear()

            if batch:
                cursor.executemany(sql, batch)
                total += len(batch)

            connection.commit()
            print(f"{table}: {total} rows imported")

    print("ALL DATA IMPORTED SUCCESSFULLY!")

except Exception as error:
    connection.rollback()
    print("IMPORT ERROR:", error)

finally:
    cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
    cursor.close()
    connection.close()


    USE Advanced_Sales_Analytics;

SHOW COLUMNS FROM Sales;



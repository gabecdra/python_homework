
import sqlite3
import os


# Connect to the database
conn = sqlite3.connect('../db/lesson.db')
cursor = conn.cursor()


# Enable foreign key support 
conn.execute("PRAGMA foreign_keys = 1")


# TASK 1: Complex JOINs with Aggregation
print("\nTask 1: Total price of each of the first 5 orders")

query1 = '''
    SELECT 
        orders.order_id,
        SUM(products.price * line_items.quantity) AS total_price
    FROM orders
    JOIN line_items ON orders.order_id = line_items.order_id
    JOIN products ON line_items.product_id = products.product_id
    GROUP BY orders.order_id
    ORDER BY orders.order_id
    LIMIT 5
'''

cursor.execute(query1)
rows = cursor.fetchall()

print("\nOrder ID | Total Price")
[print(f"{row[0]} | ${row[1]:.2f}") for row in rows]


# TASK 2: Understanding Subqueries

print("\nTask 2: Average price of orders for each customer")

query2 = '''
    SELECT 
        customers.customer_id,
        customers.customer_name,
        AVG(order_totals.total_price) AS average_total_price
    FROM customers
    LEFT JOIN (
        SELECT 
            orders.customer_id AS customer_id_b,
            SUM(products.price * line_items.quantity) AS total_price
        FROM orders
        JOIN line_items ON orders.order_id = line_items.order_id
        JOIN products ON line_items.product_id = products.product_id
        GROUP BY orders.order_id
    ) AS order_totals ON customers.customer_id = order_totals.customer_id_b
    GROUP BY customers.customer_id
    ORDER BY customers.customer_id
'''

cursor.execute(query2)
rows = cursor.fetchall()

print("\nCustomer ID | Customer Name | Average Total Price")
for row in rows:
    avg_price = row[2] if row[2] is not None else 0
    print(f"{row[0]} | {row[1]} | ${avg_price:.2f}")


# TASK 3: An Insert Transaction Based on Data
print("\nTask 3: Create a new order for Perez and Sons")

# Step 1: Get customer_id for Perez and Sons
print("\nStep 1: Finding customer 'Perez and Sons'...")
cursor.execute("SELECT customer_id FROM customers WHERE customer_name = ?", ("Perez and Sons",))
customer_result = cursor.fetchone()

if not customer_result:
    print("Customer 'Perez and Sons' not found")
else:
    customer_id = customer_result[0]
    print(f"customer ID: {customer_id}")

    # Step 2: Get employee_id for Miranda Harris
    print("\nStep 2: Finding employee 'Miranda Harris'")
    cursor.execute("SELECT employee_id FROM employees WHERE first_name = ? AND last_name = ?",
                   ("Miranda", "Harris"))
    employee_result = cursor.fetchone()

    if not employee_result:
        print("Employee 'Miranda Harris' not found")
    else:
        employee_id = employee_result[0]
        print(f"Employee ID: {employee_id}")

        # Step 3: Get product_ids of 5 least expensive products
        print("\nStep 3: Finding 5 least expensive products")
        cursor.execute("SELECT product_id, product_name, price FROM products ORDER BY price ASC LIMIT 5")
        products = cursor.fetchall()

        print("\n5 least expensive products:")
        for p in products:
            print(f"ID: {p[0]}, Name: {p[1]}, Price: ${p[2]:.2f}")

        product_ids = [p[0] for p in products]

        # Step 4: Begin transaction and insert
        print("\nStep 4: Creating order and line items...")

        try:
            # Insert the order
            cursor.execute('''
                INSERT INTO orders (customer_id, employee_id, date)
                VALUES (?, ?, date('now'))
                RETURNING order_id
            ''', (customer_id, employee_id))

            order_result = cursor.fetchone()
            order_id = order_result[0]
            print(f"Created order with ID: {order_id}")

            # Insert line items (10 of each of the 5 products)
            line_item_ids = []
            for product_id in product_ids:
                cursor.execute('''
                    INSERT INTO line_items (order_id, product_id, quantity)
                    VALUES (?, ?, 10)
                    RETURNING line_item_id
                ''', (order_id, product_id))
                line_item_id = cursor.fetchone()[0]
                line_item_ids.append(line_item_id)

            print(f"Created {len(line_item_ids)} line items")

            # Commit the transaction
            conn.commit()
            print("Transaction committed successfully!")

            # Step 5: SELECT with JOIN to show the results
            print("\nStep 5: Line items for the new order:")
            cursor.execute('''
                SELECT
                    line_items.line_item_id,
                    line_items.quantity,
                    products.product_name,
                    products.price
                FROM line_items
                JOIN products ON line_items.product_id = products.product_id
                WHERE line_items.order_id = ?
            ''', (order_id,))

            line_items = cursor.fetchall()
            print(f"\nOrder ID: {order_id}")
            print(f"{'Line Item ID'} | {'Quantity'} | {'Product Name'} | {'Price'}")
            for item in line_items:
                print(f"{item[0]} | {item[1]} | {item[2]} | ${item[3]:.2f}")

        except sqlite3.Error as e:
            print(f"Error: {e}")
            conn.rollback()
            print("Transaction rolled back")


# TASK 4: Aggregation with HAVING
print("\nTask 4: Employees with more than 5 orders")

query4 = '''
    SELECT
        employees.employee_id,
        employees.first_name,
        employees.last_name,
        COUNT(orders.order_id) AS order_count
    FROM employees
    JOIN orders ON employees.employee_id = orders.employee_id
    GROUP BY employees.employee_id
    HAVING COUNT(orders.order_id) > 5
    ORDER BY order_count DESC
'''

cursor.execute(query4)
rows = cursor.fetchall()

print(f"\n{'Employee ID'} | {'First Name'} | {'Last Name'} | {'Order Count'}")
for row in rows:
    print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]}")

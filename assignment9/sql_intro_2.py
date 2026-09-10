import sqlite3
import os
import pandas as pd

with sqlite3.connect("../db/lesson.db") as conn:
    sql_statement = '''
        SELECT li.line_item_id, li.quantity, p.product_id, p.product_name, p.price
        FROM line_items as li
        JOIN products as p
        ON li.product_id = p.product_id
'''
    df = pd.read_sql_query(sql_statement, conn)
    # First 5 lines
    print(df.head())

# Make total column
df['total'] = df['quantity'] * df['price']
print("\nNew total column:\n")
print(df['total'])

# Group by product_id

df_group = df.groupby('product_id').agg({
    'line_item_id': 'count',     # Count of orders
    'total': 'sum',              # Total sales
    'product_name': 'first'      # First product name (they're all the same)
}).reset_index()

# Rename columns for clarity
df_group.columns = ['product_id', 'order_count', 'total_sales', 'product_name']

print("\nFirst 5 lines of grouped DataFrame:")
print(df_group.head())

df_group = df_group.sort_values("product_name")
print("\nnewly sorted df:\n")
print(df_group.head())


#make the csv of the data
df_group.to_csv('order_summary.csv', index = False)
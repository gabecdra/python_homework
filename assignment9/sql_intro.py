## TASK 1: Create Database
import sqlite3
import os

conn = sqlite3.connect('../db/magazines.db')
cursor = conn.cursor()
# Enable foreign key support
cursor.execute("PRAGMA foreign_keys = 1")


# TASK 2: Define Datbase Structure


# Create publishers table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS publishers (
        publisher_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL
    )
''')

# Create magazines table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS magazines (
        magazine_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL,
        publisher_id INTEGER NOT NULL,
        FOREIGN KEY (publisher_id) REFERENCES publishers(publisher_id)
    )
''')

# Create subscribers table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS subscribers (
        subscriber_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        address TEXT NOT NULL
    )
''')

# Create subscriptions table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS subscriptions (
        subscription_id INTEGER PRIMARY KEY AUTOINCREMENT,
        magazine_id INTEGER NOT NULL,
        subscriber_id INTEGER NOT NULL,
        expiration_date TEXT NOT NULL,
        FOREIGN KEY (magazine_id) REFERENCES magazines (magazine_id),
        FOREIGN KEY (subscriber_id) REFERENCES subscribers (subscriber_id)
    )
''')

conn.commit()


## Task 3: Populate tables with data

conn.execute("PRAGMA foreign_keys = 1")

# Function to add a publisher
def add_publisher(name):
    try:
        cursor.execute("INSERT OR IGNORE INTO publishers (name) VALUES (?)", (name,))
        conn.commit()
        print(f" Added publisher: {name}")
    except sqlite3.Error as e:
        print(f" Error adding publisher {name}: {e}")

# Function to add a magazine
def add_magazine(name, publisher_name):
    try:
        # Get the publisher_id for the publisher
        cursor.execute("SELECT publisher_id FROM publishers WHERE name = ?", (publisher_name,))
        result = cursor.fetchone()
        if result:
            publisher_id = result[0]
            cursor.execute("INSERT OR IGNORE INTO magazines (name, publisher_id) VALUES (?, ?)", 
                          (name, publisher_id))
            conn.commit()
            print(f" Added magazine: {name} (publisher: {publisher_name})")
        else:
            print(f" Publisher '{publisher_name}' not found for magazine '{name}'")
    except sqlite3.Error as e:
        print(f" Error adding magazine {name}: {e}")

# Function to add a subscriber 
def add_subscriber(name, address):
    try:
        # Check if subscriber with same name AND address already exists
        cursor.execute("SELECT subscriber_id FROM subscribers WHERE name = ? AND address = ?", 
                      (name, address))
        result = cursor.fetchone()
        if result:
            print(f"  Subscriber already exists: {name} (address: {address})")
            return result[0]
        else:
            cursor.execute("INSERT INTO subscribers (name, address) VALUES (?, ?)", 
                          (name, address))
            conn.commit()
            print(f" Added subscriber: {name} (address: {address})")
            return cursor.lastrowid
    except sqlite3.Error as e:
        print(f" Error adding subscriber {name}: {e}")
        return None

# Function to add a subscription
def add_subscription(magazine_name, subscriber_name, subscriber_address, expiration_date):
    try:
        # Get magazine_id
        cursor.execute("SELECT magazine_id FROM magazines WHERE name = ?", (magazine_name,))
        mag_result = cursor.fetchone()
        if not mag_result:
            print(f"  Magazine '{magazine_name}' not found")
            return
        
        # Get subscriber_id
        cursor.execute("SELECT subscriber_id FROM subscribers WHERE name = ? AND address = ?", 
                      (subscriber_name, subscriber_address))
        sub_result = cursor.fetchone()
        if not sub_result:
            print(f" Subscriber '{subscriber_name}' not found")
            return
        
        magazine_id = mag_result[0]
        subscriber_id = sub_result[0]
        
        cursor.execute('''
            INSERT INTO subscriptions (magazine_id, subscriber_id, expiration_date)
            VALUES (?, ?, ?)
        ''', (magazine_id, subscriber_id, expiration_date))
        conn.commit()
        print(f" Added subscription: {subscriber_name} -> {magazine_name} (expires: {expiration_date})")
    except sqlite3.Error as e:
        print(f" Error adding subscription: {e}")

# Add publishers
print("\nAdding publishers...")
add_publisher("Publisher1")
add_publisher("Publisher2")
add_publisher("Publisher3")

# Add magazines
print("\nAdding magazines...")
add_magazine("Funny Magazine", "Publisher1")
add_magazine("News Magazine", "Publisher3")
add_magazine("Gossip Magazine", "Publisher2")
add_magazine("Sports Magazine", "Publisher3")
add_magazine("Business Magazine", "Publisher3")

# Add subscribers
print("\nAdding subscribers...")
add_subscriber("Bob Elvies", "123 New St, New York, NY 15000")
add_subscriber("Bob Smith", "123 Wilshire Rd, Los Angeles, CA 90000")
add_subscriber("Katherine Lol", "789 Kanye Rd, Chicago, IL 60000")
add_subscriber("Emma Larp", "321 Magic St, Atlanta, GA 30000")


print("\nAdding subscriptions...")
add_subscription("Funny Magazine", "Bob Elvies", "123 New St, New York, NY 15000", "2026-12-31")
add_subscription("News Magazine", "Bob Smith", "123 Wilshire Rd, Los Angeles, CA 90000", "2026-12-31")
add_subscription("Gossip Magazine", "Bob Smith", "123 Wilshire Rd, Los Angeles, CA 90000", "2026-12-31")
add_subscription("Sports Magazine", "Katherine Lol", "789 Kanye Rd, Chicago, IL 60000", "2026-12-31")
add_subscription("Business Magazine", "Emma Larp", "321 Magic St, Atlanta, GA 30000", "2026-12-31")

# Task 4: Write SQL Queries

# Query 1: Retrieve all subscribers
print("\nQuery 1: All subscribers:")
cursor.execute("SELECT * FROM subscribers")
rows = cursor.fetchall()
for row in rows:
    print(f"  {row}")

# Query 2: Retrieve all mags sorted by name
print("/nQuery 2: ALl mags sorted by name")
cursor.execute("SELECT * FROM magazines ORDER BY name")
rows = cursor.fetchall()
for row in rows:
    print(f"  {row}")

# Query 3: Find magazines of particular publisher
print("\nQuery 3: Magazines of specific publisher")
cursor.execute('''
    SELECT magazines.name
    FROM magazines
    JOIN publishers on magazines.publisher_id = publishers.publisher_id
    WHERE publishers.name = "Publisher3"
''')
rows = cursor.fetchall()
for row in rows:
    print(f"  {row}")

# Task 5: Read Data into a DataFrame

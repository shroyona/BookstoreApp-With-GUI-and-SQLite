import sqlite3

# Connect to the database (will create it if it doesn't exist)
MyBook = sqlite3.connect("bookstore.db")
curschool = MyBook.cursor()

# Create the BOOK table if it doesn't already exist
curschool.execute('''
CREATE TABLE IF NOT EXISTS BOOK(
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    TITLE VARCHAR(100) NOT NULL,
    AUTHOR VARCHAR(20) NOT NULL,
    PRICE REAL NOT NULL
)
''')
print("Table created")

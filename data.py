import mysql.connector

def  get_connection():
    return mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="kodkod",
    database="store_db",
)


def init_db():
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS products (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
               description VARCHAR(255) NOT NULL,
               price DECIMAL(10,2)  NOT NULL,
               quantity INT  NOT NULL,
               category VARCHAR(50) NOT NULL, 
               created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP 
            )
            """
        )
    finally:
        connection.close()
        
        
def all_products():
    connection = get_connection()
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT* FROM products ORDER BY id")
        print("1")
        return cursor.fetchall()
    finally:
        connection.close()
def product_id(id):
    connection = get_connection()
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT* FROM products WHERE id=%s", (id,))
        print("1")
        return cursor.fetchone()
    finally:
        connection.close()
        
def add_product(prodect):
    connection = get_connection()
    try:
        
        cursor = connection.cursor()
        cursor.execute("INSERT INTO products (name,description,price,quantity,category) VALUES (%s, %s, %s, %s, %s)",
        (prodect.name,prodect.description, prodect.price, prodect.quantity, prodect.category))
        
        connection.commit()
        new_id = cursor.lastrowid
    finally:
        connection.close()
    return new_id

def update(id,prodect):
    connection = get_connection()
    try:
        
        cursor = connection.cursor()
        cursor.execute("UPDATE products SET name=%s,description=%s,price=%s,quantity=%s,category=%s WHERE id=%s",
        (prodect.name,prodect.description, prodect.price, prodect.quantity, prodect.category,id))
        connection.commit()
        return cursor.fetchone()
    finally:
        connection.close()
      
        
        
    
def delete(id:int):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM products WHERE id=id")
        print("1")
        connection.commit()
        
        
    finally:
        connection.close()

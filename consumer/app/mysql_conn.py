import mysql.connector
import os
import time


def get_conn():
    for i in range(10):
        try:
            conn = mysql.connector.connect(
                host=os.getenv('MYSQL_HOST'),
                port=int(os.getenv('MYSQL_PORT')),
                user=os.getenv('MYSQL_USER'),
                password=os.getenv('MYSQL_PASSWORD'),
                database=os.getenv('MYSQL_DATABASE')
            )
            print("Connected to MySQL")
            return conn

        except mysql.connector.Error as e:
            print(f"MySQL not ready, retry {i+1}/10...")
            time.sleep(3)

    raise Exception("Could not connect to MySQL")

        
def init_db(conn):
    cursor = conn.cursor()
    
    sql = '''CREATE TABLE customers (
    customer_number INTEGER,
    customer_name VARCHAR(255),
    contact_last_name VARCHAR(100),
    contact_first_name VARCHAR(100),
    phone VARCHAR(50),
    address_line1 VARCHAR(255),
    address_line2 VARCHAR(255),
    city VARCHAR(100),
    state VARCHAR(100),
    postal_code VARCHAR(20),
    country VARCHAR(100),
    sales_rep_employee_number INTEGER,
    credit_limit VARCHAR(20)
    );
    '''
    
    cursor.execute(sql)
    
    conn.commit()
    
    sql = '''CREATE TABLE orders (
    order_number INTEGER,
    order_date DATE,
    required_date DATE,
    shipped_date DATE,
    status VARCHAR(50),
    comments TEXT,
    customer_number INTEGER
    );
    '''
    
    cursor.execute(sql)

    conn.commit()
    

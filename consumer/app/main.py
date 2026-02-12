from bson import decode
from kafka_sub import consumer
import json
from mysql_conn import get_conn, init_db


conn = get_conn()

init_db(conn)

cursor = conn.cursor(dictionary=True)
    
try:
    while True:
        msg = consumer.poll(1.0)

        if msg is None:
            continue

        if msg.error():
            print("Kafka error:", msg.error())
            continue

        data = decode(msg.value())
        # data_str = msg.value().decode('utf-8')

        # data = json.loads(data_str)

        if data.get("type") == "customer":
            cursor.execute("""
                INSERT INTO customers (
                    customer_number, customer_name, contact_last_name,
                    contact_first_name, phone, address_line1, address_line2,
                    city, state, postal_code, country,
                    sales_rep_employee_number, credit_limit
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);
            """, (
                data["customerNumber"],
                data["customerName"],
                data["contactLastName"],
                data["contactFirstName"],
                data["phone"],
                data["addressLine1"],
                data.get("addressLine2"),
                data["city"],
                data.get("state"),
                data.get("postalCode"),
                data["country"],
                data.get("salesRepEmployeeNumber"),
                float(data["creditLimit"])
            ))

        elif data.get("type") == "order":
            cursor.execute("""
                INSERT INTO orders (
                    order_number, order_date, required_date,
                    shipped_date, status, comments, customer_number
                ) VALUES (%s, %s, %s, %s, %s, %s, %s);
            """, (
                data["orderNumber"],
                data["orderDate"],
                data["requiredDate"],
                data.get("shippedDate"),
                data["status"],
                data.get("comments"),
                data["customerNumber"]
            ))

        consumer.commit(msg)
        
except KeyboardInterrupt:
    pass
finally:
    consumer.close()
    cursor.close()
    conn.commit()
    conn.close()        
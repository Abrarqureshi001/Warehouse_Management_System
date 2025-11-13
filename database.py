import sqlite3
import os
from datetime import datetime, timedelta

class Database:
    def __init__(self, db_path='../database/warehouse.db'):
        self.db_path = db_path
        self.init_database()

    def get_connection(self):
        return sqlite3.connect(self.db_path)

    def init_database(self):
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                role TEXT NOT NULL
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_name TEXT NOT NULL,
                order_id TEXT UNIQUE NOT NULL,
                received_date DATE NOT NULL,
                dispatch_date DATE,
                delivery_address TEXT NOT NULL,
                distance_km INTEGER NOT NULL,
                estimated_days INTEGER NOT NULL,
                estimated_delivery_date DATE NOT NULL,
                delivered_date DATE,
                status TEXT NOT NULL
            )
        ''')
        
        cursor.execute('''
            INSERT OR IGNORE INTO users (username, password, role) 
            VALUES ('admin', 'admin', 'admin')
        ''')
        cursor.execute('''
            INSERT OR IGNORE INTO users (username, password, role) 
            VALUES ('user', 'user', 'user')
        ''')
        
        today = datetime.now().strftime('%Y-%m-%d')
        estimated_delivery1 = (datetime.now() + timedelta(days=3)).strftime('%Y-%m-%d')
        estimated_delivery2 = (datetime.now() + timedelta(days=2)).strftime('%Y-%m-%d')
        
        cursor.execute('''
            INSERT OR IGNORE INTO products 
            (product_name, order_id, received_date, delivery_address, distance_km, 
             estimated_days, estimated_delivery_date, status) 
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', ('Laptop', 'ORD001', today, '123 Main St, New York, NY', 250, 3, estimated_delivery1, 'Received'))
        
        cursor.execute('''
            INSERT OR IGNORE INTO products 
            (product_name, order_id, received_date, dispatch_date, delivery_address, distance_km, 
             estimated_days, estimated_delivery_date, status) 
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', ('Smartphone', 'ORD002', today, today, '456 Oak Ave, Los Angeles, CA', 150, 2, estimated_delivery2, 'In Transit'))
        
        conn.commit()
        conn.close()

    def authenticate_user(self, username, password):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, username, role FROM users 
            WHERE username = ? AND password = ?
        ''', (username, password))
        
        user = cursor.fetchone()
        conn.close()
        
        if user:
            return {
                'id': user[0],
                'username': user[1],
                'role': user[2]
            }
        return None

    def add_product(self, product_data):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        estimated_days = (product_data['distance_km'] + 99) // 100
        estimated_delivery_date = (datetime.now() + timedelta(days=estimated_days)).strftime('%Y-%m-%d')
        
        cursor.execute('''
            INSERT INTO products 
            (product_name, order_id, received_date, delivery_address, distance_km, 
             estimated_days, estimated_delivery_date, status) 
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            product_data['product_name'],
            product_data['order_id'],
            datetime.now().strftime('%Y-%m-%d'),
            product_data['delivery_address'],
            product_data['distance_km'],
            estimated_days,
            estimated_delivery_date,
            product_data['status']
        ))
        
        conn.commit()
        product_id = cursor.lastrowid
        conn.close()
        
        return product_id

    def get_all_products(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM products ORDER BY received_date DESC
        ''')
        
        products = []
        for row in cursor.fetchall():
            products.append({
                'id': row[0],
                'product_name': row[1],
                'order_id': row[2],
                'received_date': row[3],
                'dispatch_date': row[4],
                'delivery_address': row[5],
                'distance_km': row[6],
                'estimated_days': row[7],
                'estimated_delivery_date': row[8],
                'delivered_date': row[9],
                'status': row[10]
            })
        
        conn.close()
        return products

    def get_product_by_order_id(self, order_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM products WHERE order_id = ?
        ''', (order_id,))
        
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return {
                'id': row[0],
                'product_name': row[1],
                'order_id': row[2],
                'received_date': row[3],
                'dispatch_date': row[4],
                'delivery_address': row[5],
                'distance_km': row[6],
                'estimated_days': row[7],
                'estimated_delivery_date': row[8],
                'delivered_date': row[9],
                'status': row[10]
            }
        return None

    def update_product_status(self, order_id, new_status):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        update_fields = {'status': new_status}
        
        if new_status == 'In Transit':
            update_fields['dispatch_date'] = datetime.now().strftime('%Y-%m-%d')
        elif new_status == 'Delivered':
            update_fields['delivered_date'] = datetime.now().strftime('%Y-%m-%d')
        
        set_clause = ', '.join([f"{field} = ?" for field in update_fields.keys()])
        values = list(update_fields.values())
        values.append(order_id)
        
        cursor.execute(f'''
            UPDATE products SET {set_clause} WHERE order_id = ?
        ''', values)
        
        conn.commit()
        success = cursor.rowcount > 0
        conn.close()
        
        return success
from datetime import datetime

class User:
    def __init__(self, id, username, role):
        self.id = id
        self.username = username
        self.role = role

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'role': self.role
        }

class Product:
    def __init__(self, id, product_name, order_id, received_date, dispatch_date, 
                 delivery_address, distance_km, estimated_days, estimated_delivery_date, 
                 delivered_date, status):
        self.id = id
        self.product_name = product_name
        self.order_id = order_id
        self.received_date = received_date
        self.dispatch_date = dispatch_date
        self.delivery_address = delivery_address
        self.distance_km = distance_km
        self.estimated_days = estimated_days
        self.estimated_delivery_date = estimated_delivery_date
        self.delivered_date = delivered_date
        self.status = status

    def to_dict(self):
        return {
            'id': self.id,
            'product_name': self.product_name,
            'order_id': self.order_id,
            'received_date': self.received_date,
            'dispatch_date': self.dispatch_date,
            'delivery_address': self.delivery_address,
            'distance_km': self.distance_km,
            'estimated_days': self.estimated_days,
            'estimated_delivery_date': self.estimated_delivery_date,
            'delivered_date': self.delivered_date,
            'status': self.status
        }

    def is_delayed(self):
        if self.status == 'Delivered':
            return False
        
        try:
            estimated_date = datetime.strptime(self.estimated_delivery_date, '%Y-%m-%d')
            return estimated_date < datetime.now()
        except (ValueError, TypeError):
            return False

    def get_progress_percentage(self):
        status_progress = {
            'Received': 33,
            'In Transit': 66,
            'Delivered': 100
        }
        return status_progress.get(self.status, 0)

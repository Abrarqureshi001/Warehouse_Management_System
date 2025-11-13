from flask import Blueprint, request, session, jsonify
from database import Database
from models import Product

product_bp = Blueprint('products', __name__)
db = Database()

def require_admin(f):
    def decorated_function(*args, **kwargs):
        if 'role' not in session or session['role'] != 'admin':
            return jsonify({
                'success': False,
                'message': 'Admin access required'
            }), 403
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function

@product_bp.route('/api/products', methods=['GET'])
@require_admin
def get_all_products():
    try:
        products_data = db.get_all_products()
        products = []
        
        for product_data in products_data:
            product = Product(
                product_data['id'],
                product_data['product_name'],
                product_data['order_id'],
                product_data['received_date'],
                product_data['dispatch_date'],
                product_data['delivery_address'],
                product_data['distance_km'],
                product_data['estimated_days'],
                product_data['estimated_delivery_date'],
                product_data['delivered_date'],
                product_data['status']
            )
            
            product_dict = product.to_dict()
            product_dict['is_delayed'] = product.is_delayed()
            products.append(product_dict)
        
        return jsonify({
            'success': True,
            'products': products
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error fetching products: {str(e)}'
        }), 500

@product_bp.route('/api/products', methods=['POST'])
@require_admin
def add_product():
    try:
        data = request.get_json()
        
        required_fields = ['product_name', 'order_id', 'delivery_address', 'distance_km', 'status']
        for field in required_fields:
            if field not in data or not data[field]:
                return jsonify({
                    'success': False,
                    'message': f'{field.replace("_", " ").title()} is required'
                }), 400
        
        valid_statuses = ['Received', 'In Transit', 'Delivered']
        if data['status'] not in valid_statuses:
            return jsonify({
                'success': False,
                'message': f'Status must be one of: {", ".join(valid_statuses)}'
            }), 400
        
        try:
            distance_km = int(data['distance_km'])
            if distance_km <= 0:
                return jsonify({
                    'success': False,
                    'message': 'Distance must be a positive number'
                }), 400
        except (ValueError, TypeError):
            return jsonify({
                'success': False,
                'message': 'Distance must be a valid number'
            }), 400
        
        product_data = {
            'product_name': data['product_name'].strip(),
            'order_id': data['order_id'].strip(),
            'delivery_address': data['delivery_address'].strip(),
            'distance_km': distance_km,
            'status': data['status']
        }
        
        product_id = db.add_product(product_data)
        
        return jsonify({
            'success': True,
            'message': 'Product added successfully',
            'product_id': product_id
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error adding product: {str(e)}'
        }), 500

@product_bp.route('/api/products/<order_id>', methods=['PUT'])
@require_admin
def update_product_status(order_id):
    try:
        data = request.get_json()
        
        if 'status' not in data:
            return jsonify({
                'success': False,
                'message': 'Status is required'
            }), 400
        
        valid_statuses = ['Received', 'In Transit', 'Delivered']
        if data['status'] not in valid_statuses:
            return jsonify({
                'success': False,
                'message': f'Status must be one of: {", ".join(valid_statuses)}'
            }), 400
        
        success = db.update_product_status(order_id, data['status'])
        
        if success:
            return jsonify({
                'success': True,
                'message': f'Product {order_id} status updated to {data["status"]}'
            })
        else:
            return jsonify({
                'success': False,
                'message': f'Product with order ID {order_id} not found'
            }), 404
            
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error updating product: {str(e)}'
        }), 500

@product_bp.route('/api/products/track/<order_id>', methods=['GET'])
def track_product(order_id):
    try:
        product_data = db.get_product_by_order_id(order_id)
        
        if product_data:
            product = Product(
                product_data['id'],
                product_data['product_name'],
                product_data['order_id'],
                product_data['received_date'],
                product_data['dispatch_date'],
                product_data['delivery_address'],
                product_data['distance_km'],
                product_data['estimated_days'],
                product_data['estimated_delivery_date'],
                product_data['delivered_date'],
                product_data['status']
            )
            
            product_dict = product.to_dict()
            product_dict['is_delayed'] = product.is_delayed()
            product_dict['progress_percentage'] = product.get_progress_percentage()
            
            return jsonify({
                'success': True,
                'product': product_dict,
                'message': 'Product found'
            })
        else:
            return jsonify({
                'success': False,
                'message': f'Product with order ID {order_id} not found'
            }), 404
            
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error tracking product: {str(e)}'
        }), 500
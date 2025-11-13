from flask import Blueprint, request, session, jsonify
from database import Database

user_bp = Blueprint('users', __name__)
db = Database()

@user_bp.route('/api/user/profile', methods=['GET'])
def get_user_profile():
    try:
        if 'user_id' not in session:
            return jsonify({
                'success': False,
                'message': 'User not authenticated'
            }), 401
        
        user_data = {
            'id': session['user_id'],
            'username': session['username'],
            'role': session['role']
        }
        
        return jsonify({
            'success': True,
            'user': user_data
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error fetching user profile: {str(e)}'
        }), 500

@user_bp.route('/api/user/dashboard', methods=['GET'])
def get_user_dashboard():
    try:
        if 'user_id' not in session:
            return jsonify({
                'success': False,
                'message': 'User not authenticated'
            }), 401
        
        products_data = db.get_all_products()
        
        total_products = len(products_data)
        delivered_count = sum(1 for p in products_data if p['status'] == 'Delivered')
        in_transit_count = sum(1 for p in products_data if p['status'] == 'In Transit')
        received_count = sum(1 for p in products_data if p['status'] == 'Received')
        
        stats = {
            'total_products': total_products,
            'delivered': delivered_count,
            'in_transit': in_transit_count,
            'received': received_count
        }
        
        return jsonify({
            'success': True,
            'stats': stats
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error fetching dashboard data: {str(e)}'
        }), 500

@user_bp.route('/api/user/recent-products', methods=['GET'])
def get_recent_products():
    try:
        if 'user_id' not in session:
            return jsonify({
                'success': False,
                'message': 'User not authenticated'
            }), 401
        
        products_data = db.get_all_products()
        recent_products = products_data[:10]
        
        formatted_products = []
        for product in recent_products:
            formatted_products.append({
                'order_id': product['order_id'],
                'product_name': product['product_name'],
                'status': product['status'],
                'estimated_delivery_date': product['estimated_delivery_date']
            })
        
        return jsonify({
            'success': True,
            'products': formatted_products
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error fetching recent products: {str(e)}'
        }), 500
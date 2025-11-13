from flask import Blueprint, request, session, jsonify
from database import Database
from models import User

auth_bp = Blueprint('auth', __name__)
db = Database()

@auth_bp.route('/api/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        
        if not data or 'username' not in data or 'password' not in data:
            return jsonify({
                'success': False,
                'message': 'Username and password are required'
            }), 400
        
        username = data['username'].strip()
        password = data['password'].strip()
        
        user_data = db.authenticate_user(username, password)
        
        if user_data:
            user = User(user_data['id'], user_data['username'], user_data['role'])
            
            session['user_id'] = user.id
            session['username'] = user.username
            session['role'] = user.role
            
            return jsonify({
                'success': True,
                'user': user.to_dict(),
                'message': f'Welcome {user.username}!'
            })
        else:
            return jsonify({
                'success': False,
                'message': 'Invalid username or password'
            }), 401
            
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Login error: {str(e)}'
        }), 500

@auth_bp.route('/api/logout', methods=['POST'])
def logout():
    try:
        session.clear()
        
        return jsonify({
            'success': True,
            'message': 'Logged out successfully'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Logout error: {str(e)}'
        }), 500

@auth_bp.route('/api/check-auth', methods=['GET'])
def check_auth():
    try:
        if 'user_id' in session:
            user = User(session['user_id'], session['username'], session['role'])
            return jsonify({
                'authenticated': True,
                'user': user.to_dict()
            })
        else:
            return jsonify({
                'authenticated': False,
                'user': None
            })
            
    except Exception as e:
        return jsonify({
            'authenticated': False,
            'user': None,
            'message': f'Auth check error: {str(e)}'
        }), 500
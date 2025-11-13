# Main Flask application
from flask import Flask, session
from flask_cors import CORS
from flask_session import Session
import os

# Import routes
from routes.auth_routes import auth_bp
from routes.product_routes import product_bp
from routes.user_routes import user_bp

# Initialize Flask application
def create_app():
    app = Flask(__name__)
    
    # Configuration
    app.config['SECRET_KEY'] = 'warehouse_tracking_secret_key_2024'
    app.config['SESSION_TYPE'] = 'filesystem'
    app.config['SESSION_PERMANENT'] = False
    app.config['SESSION_USE_SIGNER'] = True
    
    # Enable CORS for frontend communication
    CORS(app, supports_credentials=True)
    
    # Initialize session
    Session(app)
    
    # Register blueprints (routes)
    app.register_blueprint(auth_bp)
    app.register_blueprint(product_bp)
    app.register_blueprint(user_bp)
    
    return app

# Create the application
app = create_app()

@app.route('/')
def home():
    return {
        'message': 'Warehouse Delivery Tracking System API',
        'version': '1.0.0',
        'endpoints': {
            'auth': ['/api/login', '/api/logout', '/api/check-auth'],
            'products': ['/api/products', '/api/products/<order_id>', '/api/products/track/<order_id>'],
            'users': ['/api/user/profile', '/api/user/dashboard', '/api/user/recent-products']
        }
    }

@app.route('/api/health')
def health_check():
    return {
        'status': 'healthy',
        'service': 'Warehouse Tracking API',
        'timestamp': '2024-01-01T00:00:00Z'
    }

if __name__ == '__main__':
    print("Starting Warehouse Delivery Tracking System...")
    print("Backend API will be available at: http://localhost:5000")
    print("Make sure to run the frontend React app separately")
    
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True,
        threaded=True
    )
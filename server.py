from flask import Flask, jsonify, request, render_template
from flask_cors import CORS
import os
from pathlib import Path
from dotenv import load_dotenv
from database import (
    init_db, save_message, get_all_messages, delete_message,
    record_visitor, get_visitor_stats, get_admin_stats
)

# Load environment variables
load_dotenv()

# Get the absolute path to the project directory
BASE_DIR = Path(__file__).parent
TEMPLATE_DIR = BASE_DIR / 'templates'
STATIC_DIR = BASE_DIR / 'static'

# Initialize Flask app with proper paths
app = Flask(__name__, 
            template_folder=str(TEMPLATE_DIR),
            static_folder=str(STATIC_DIR),
            static_url_path='/static')
CORS(app)

# Configuration
ADMIN_PASSWORD = os.getenv('ADMIN_PASSWORD', 'admin123')
SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-here')

# Initialize database
init_db()

@app.route('/')
def home():
    """Serve the home page"""
    record_visitor()
    return render_template('index.html')

@app.route('/admin')
def admin():
    """Serve the admin page"""
    return render_template('admin.html')

# ===== API Routes =====

@app.route('/api/visitor', methods=['GET'])
def get_visitor_count():
    """Get current visitor count"""
    record_visitor()
    stats = get_visitor_stats()
    return jsonify(stats)

@app.route('/api/contact', methods=['POST'])
def contact():
    """Handle contact form submission"""
    try:
        data = request.json
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        message = data.get('message', '').strip()
        
        # Validation
        if not name or not email or not message:
            return jsonify({
                'success': False,
                'message': 'All fields are required'
            }), 400
        
        if len(message) < 10:
            return jsonify({
                'success': False,
                'message': 'Message must be at least 10 characters'
            }), 400
        
        # Save message
        if save_message(name, email, message):
            return jsonify({
                'success': True,
                'message': 'Message saved successfully'
            })
        else:
            return jsonify({
                'success': False,
                'message': 'Error saving message'
            }), 500
            
    except Exception as e:
        print(f"Error in contact route: {e}")
        return jsonify({
            'success': False,
            'message': 'Server error'
        }), 500

@app.route('/api/admin/login', methods=['POST'])
def admin_login():
    """Admin login endpoint"""
    try:
        data = request.json
        password = data.get('password', '')
        
        if password == ADMIN_PASSWORD:
            # In production, use JWT or session tokens
            return jsonify({
                'success': True,
                'token': 'admin_token_' + SECRET_KEY,
                'message': 'Login successful'
            })
        else:
            return jsonify({
                'success': False,
                'message': 'Invalid password'
            }), 401
            
    except Exception as e:
        print(f"Error in login: {e}")
        return jsonify({
            'success': False,
            'message': 'Server error'
        }), 500

@app.route('/api/admin/stats', methods=['GET'])
def admin_stats():
    """Get admin statistics"""
    # In production, verify authentication token
    stats = get_admin_stats()
    return jsonify(stats)

@app.route('/api/admin/messages', methods=['GET'])
def get_messages():
    """Get all messages"""
    # In production, verify authentication token
    messages = get_all_messages()
    return jsonify({'messages': messages})

@app.route('/api/admin/messages/<int:message_id>', methods=['DELETE'])
def delete_msg(message_id):
    """Delete a specific message"""
    # In production, verify authentication token
    try:
        if delete_message(message_id):
            return jsonify({
                'success': True,
                'message': 'Message deleted successfully'
            })
        else:
            return jsonify({
                'success': False,
                'message': 'Error deleting message'
            }), 500
    except Exception as e:
        print(f"Error deleting message: {e}")
        return jsonify({
            'success': False,
            'message': 'Server error'
        }), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'ok',
        'message': 'Server is running'
    })

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        'success': False,
        'message': 'Endpoint not found'
    }), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return jsonify({
        'success': False,
        'message': 'Server error'
    }), 500

if __name__ == '__main__':
    # Run the Flask app
    debug_mode = os.getenv('DEBUG', 'False').lower() == 'true'
    app.run(
        host='0.0.0.0',
        port=int(os.getenv('PORT', 5000)),
        debug=debug_mode
    )

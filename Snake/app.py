"""
VENOM-3.o - Main Flask Application
Snake Classification Web App
"""
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os

# Import routes
from routes.classify import classify_bp
from routes.snakes import snakes_bp
from models.database import init_db

app = Flask(__name__, static_folder='frontend/build', static_url_path='')
CORS(app)

# Register blueprints
app.register_blueprint(classify_bp, url_prefix='/api')
app.register_blueprint(snakes_bp, url_prefix='/api')

# Initialize database
init_db()

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve_react_app(path):
    """Serve React app for all non-API routes"""
    if path.startswith('api/'):
        return jsonify({'error': 'API endpoint not found'}), 404
    
    # Check if build directory exists
    if not os.path.exists(app.static_folder):
        return f'''
        <html>
        <head><title>VENOM-3.o - Setup Required</title></head>
        <body style="font-family: Arial; padding: 40px; background: #1a1a1a; color: #e0e0e0;">
            <h1 style="color: #f59e0b;">⚠️ Frontend Not Built</h1>
            <p>The frontend build directory is missing. Please build the frontend first:</p>
            <pre style="background: #2a2a2a; padding: 20px; border-radius: 5px; color: #10b981;">
# If using PowerShell (fix execution policy first):
npm install
npm run build

# Or use Command Prompt instead:
npm install
npm run build
            </pre>
            <p>See <strong>SETUP.md</strong> or <strong>WINDOWS_SETUP.md</strong> for detailed instructions.</p>
            <p style="margin-top: 30px; color: #a0a0a0;">
            API endpoints are available:<br>
            • <a href="/api/snakes" style="color: #8b5cf6;">/api/snakes</a><br>
            • <a href="/api/classify" style="color: #8b5cf6;">/api/classify</a> (POST)
            </p>
        </body>
        </html>
        ''', 503
    
    # Check if index.html exists
    index_path = os.path.join(app.static_folder, 'index.html')
    if not os.path.exists(index_path):
        return f'''
        <html>
        <head><title>VENOM-3.o - Setup Required</title></head>
        <body style="font-family: Arial; padding: 40px; background: #1a1a1a; color: #e0e0e0;">
            <h1 style="color: #f59e0b;">⚠️ Build Incomplete</h1>
            <p>The frontend build is incomplete. Please rebuild:</p>
            <pre style="background: #2a2a2a; padding: 20px; border-radius: 5px; color: #10b981;">
npm run build
            </pre>
        </body>
        </html>
        ''', 503
    
    # Serve static files if they exist
    if path != '' and os.path.exists(os.path.join(app.static_folder, path)):
        return send_from_directory(app.static_folder, path)
    
    # Serve index.html for all other routes (React Router)
    return send_from_directory(app.static_folder, 'index.html')

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)

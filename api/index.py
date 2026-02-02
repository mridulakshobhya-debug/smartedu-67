import sys
import os
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from werkzeug.exceptions import HTTPException

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

from config import config_by_name
from extensions import db

# Determine environment
env = os.getenv("FLASK_ENV", "production" if os.getenv("VERCEL") else "development")

# Create Flask app
app = Flask(__name__, static_folder="../frontend", static_url_path="/")

# Configure based on environment
instance_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'instance')
os.makedirs(instance_path, exist_ok=True)

app.config.from_object(config_by_name.get(env, config_by_name["development"]))
app.config['INSTANCE_PATH'] = instance_path

# Enable CORS
CORS(
    app,
    resources={r"/api/*": {
        "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
        "allow_headers": ["Content-Type", "Authorization"],
        "supports_credentials": True
    }},
    supports_credentials=True
)

# Initialize database
db.init_app(app)

# Import routes AFTER db initialization
from routes.book_routes import bp as book_bp
from routes.lesson_routes import bp as lesson_bp
from routes.chatbot_routes import bp as chatbot_bp
from routes.auth import bp as auth_bp
from routes.ai_tools_routes import bp as ai_tools_bp

# Register blueprints
app.register_blueprint(book_bp, url_prefix="/api")
app.register_blueprint(lesson_bp, url_prefix="/api")
app.register_blueprint(chatbot_bp, url_prefix="/api")
app.register_blueprint(ai_tools_bp, url_prefix="/api")
app.register_blueprint(auth_bp, url_prefix="/api/auth")

# HTML Routes
@app.route("/")
def home():
    return send_file("../frontend/index.html")

@app.route("/elearning.html")
def elearning():
    return send_file("../frontend/elearning.html")

@app.route("/ai-tools.html")
def ai_tools():
    return send_file("../frontend/ai-tools.html")

@app.route("/chatbot.html")
def chatbot_page():
    return send_file("../frontend/chatbot.html")

@app.route("/login.html")
def login():
    return send_file("../frontend/login.html")

@app.route("/signup.html")
def signup():
    return send_file("../frontend/signup.html")

@app.route("/course.html")
def course():
    return send_file("../frontend/course.html")

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Route not found", "path": request.path}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({"error": "Internal server error"}), 500

@app.errorhandler(Exception)
def handle_exception(e):
    if isinstance(e, HTTPException):
        return jsonify({"error": e.description}), e.code
    return jsonify({"error": "Internal server error", "details": str(e)}), 500

# Initialize database tables on startup
def init_db():
    """Initialize database tables"""
    with app.app_context():
        try:
            db.create_all()
        except Exception as e:
            print(f"Warning: Could not create tables: {e}")

init_db()

# Vercel handler (required for serverless functions)
def handler(request):
    """WSGI handler for Vercel serverless functions"""
    with app.app_context():
        db.create_all()
    return app(request.environ, request.start_response)

# Local development server
if __name__ == "__main__":
    init_db()
    app.run(
        debug=(env == "development"),
        host="0.0.0.0",
        port=5000,
        use_reloader=False,
        threaded=True
    )


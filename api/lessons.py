import sys
import os
from flask import Flask
from flask_cors import CORS

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

from config import config_by_name
from extensions import db
from flask import request, jsonify

app = Flask(__name__)
app.config.from_object(config_by_name["development"])

CORS(app, resources={r"/api/*": {"methods": ["GET", "POST", "PUT", "DELETE"], "allow_headers": ["Content-Type"]}})

db.init_app(app)

from models.lesson import Lesson

@app.route('/api/lessons', methods=['GET'])
def get_lessons():
    """Get lessons - no age requirement for inclusive access"""
    try:
        subject = request.args.get("subject", type=str)
        difficulty = request.args.get("difficulty", type=str)
        
        query = Lesson.query
        
        if subject:
            query = query.filter_by(subject=subject)
        
        if difficulty:
            query = query.filter_by(difficulty=difficulty)
        
        lessons = query.all()
        
        return jsonify({
            "success": True,
            "count": len(lessons),
            "data": [l.to_dict() for l in lessons]
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/lessons/<int:lesson_id>', methods=['GET'])
def get_lesson(lesson_id):
    """Get a specific lesson by ID"""
    try:
        lesson = Lesson.query.get(lesson_id)
        
        if not lesson:
            return jsonify({"error": "Lesson not found"}), 404
        
        return jsonify({
            "success": True,
            "data": lesson.to_dict()
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

def handler(request):
    with app.app_context():
        db.create_all()
    return app(request.environ, request.start_response)

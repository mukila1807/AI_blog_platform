from flask import Blueprint, request, jsonify
from blog_app.services.ai_services import generate_content

ai_bp = Blueprint("ai", __name__)

@ai_bp.route("/", methods=["POST"])
def generate_ai_content():
    data = request.get_json()
    prompt = data.get("prompt", "")
    result = generate_content(prompt)
    return jsonify({"result": result})

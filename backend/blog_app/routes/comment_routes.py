from flask import Blueprint, request, jsonify
from blog_app.services.sentiment import analyze_sentiment


comment_bp = Blueprint("comments", __name__)

@comment_bp.route("/", methods=["POST"])
def add_comment():
    data = request.json
    sentiment = analyze_sentiment(data["comment"])

    if sentiment == "negative":
        return jsonify({"message": "Comment blocked due to negative sentiment"}), 403

    return jsonify({
        "message": "Comment approved",
        "sentiment": sentiment
    })

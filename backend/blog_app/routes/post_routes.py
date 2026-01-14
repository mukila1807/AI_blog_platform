from flask import Blueprint, request, jsonify
from blog_app import mongo

post_bp = Blueprint("post_bp", __name__)

@post_bp.route("/posts/", methods=["POST"])
def create_post():
    data = request.get_json()

    if not data:
        return jsonify({"error": "No data received"}), 400

    post = {
        "title": data.get("title"),
        "content": data.get("content")
    }

    mongo.db.posts.insert_one(post)
    return jsonify({"message": "Post created successfully"}), 201


@post_bp.route("/posts/", methods=["GET"])
def get_posts():
    posts = mongo.db.posts.find()

    result = []
    for post in posts:
        result.append({
            "id": str(post["_id"]),
            "title": post["title"],
            "content": post["content"]
        })

    return jsonify(result), 200

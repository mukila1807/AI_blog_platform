from flask import Flask
from flask_cors import CORS
from flask_pymongo import PyMongo

mongo = PyMongo()   # ✅ mongo defined FIRST

def create_app():
    app = Flask(__name__)

    # Local MongoDB (Compass)
    app.config["MONGO_URI"] = "mongodb://localhost:27017/blogdb"

    mongo.init_app(app)
    CORS(app)

    # ✅ import routes ONLY AFTER mongo is ready
    from .routes.post_routes import post_bp
    app.register_blueprint(post_bp)

    return app

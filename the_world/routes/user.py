from flask import Blueprint, request, jsonify, current_app, g
from the_world.models import Users
from the_world.extensions import db
from sqlalchemy.exc import IntegrityError
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
from dotenv import load_dotenv
from functools import wraps
import jwt
from jwt import ExpiredSignatureError
from the_world.auth import token_required

user_bp = Blueprint("Users", __name__)

@user_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json(silent=True) or {} 

    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    if not username:
        return jsonify({"error": {
             "code" : "VALIDATION_ERROR",
             "message" : "username is required"
        } }), 400

    if not email:
         return jsonify({"error": {
                      "code" : "VALIDATION_ERROR",
                      "message" : "email is required"
                 } }), 400

    if not password:
         return jsonify({"error": {
                      "code" : "VALIDATION_ERROR",
                      "message" : "password is required"
                 } }), 400

    existing_user = Users.query.filter_by(username=username).first()
    if existing_user:
         return jsonify({
              "error": {
                   "code" : "CONFLICT",
                   "message": "username is already taken"
              }
         }), 409
    existing_email = Users.query.filter_by(email=email).first()
    if existing_email:
         return jsonify({
              "error": {
                   "code" : "CONFLICT",
                   "message" : "email is already taken"
              }
         }), 409
    
    password_hash = generate_password_hash(password)
  
    
    user = Users(
             username=username,
             password_hash=password_hash,
             email=email
        )        
    db.session.add(user)
    db.session.commit()
    return jsonify(
            {
                "username": user.username,
                "email": user.email,
                "created_at" : user.created_at.isoformat()
            }
        ), 201

@user_bp.post("/login")
def login():
    data = request.get_json(silent=True) or {}
    print("LOGIN DATA:", data)

    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"error": "username and password are required"}), 400

    user = Users.query.filter_by(username=username).first()
    lifetime_minutes = current_app.config["JWT_LIFETIME_MINUTES"]
    exp = datetime.utcnow() + timedelta(minutes=lifetime_minutes)

    if user is not None and check_password_hash(user.password_hash, password):
        payload = {
            "sub": str(user.id),
            "role": "player",
            "exp": exp,
    
        }

        token = jwt.encode(payload, current_app.config["JWT_SECRET"], algorithm="HS256")

        return jsonify(
            {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "token": token,
                "role" : user.role,
            }
        ), 200
    

    return jsonify({"error": "invalid credentials"}), 401


@user_bp.route("/profile", methods=["GET"])
@token_required
def my_profile():
    user = g.current_user
    return jsonify({
          "id": user["id"],
          "username": user["username"],
          "email": user["email"],
          "created_at": user["created_at"],
          "role": user["role"]
             }), 200


@user_bp.route("/profile", methods=["PATCH"])
@token_required
def change_username():
    user = g.current_user
    data = request.get_json(silent=True) or {}
    new_username = data.get("username")

    if not new_username:
        return jsonify({"error": "username is required"}), 400

    existing_user = Users.query.filter_by(username=new_username).first()
    if existing_user:
        return jsonify({"error": "username is already taken"}), 409

    user_record = Users.query.get(user["id"])
    user_record.username = new_username
    db.session.commit()

    return jsonify({
        "id": user_record.id,
        "username": user_record.username,
        "email": user_record.email,
        "created_at": user_record.created_at.isoformat()
    }), 200


@user_bp.route("/admin/ping", methods=["GET"])
@token_required
def admin_ping():
    user = g.current_user
    if user["role"] != "admin":
        return jsonify({"error": "Player cannot access"}), 403
    

    return jsonify({"message": "Admin access granted"}), 200
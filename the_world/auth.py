from functools import wraps
from flask import current_app, request, jsonify, g
import jwt
from jwt import ExpiredSignatureError
from the_world.models import Users
# from config import INTERNAL_SERVICE_TOKEN

def decode_token(token):
    payload = jwt.decode(
        token,
        current_app.config["JWT_SECRET"],
        algorithms=["HS256"],
    )
    return payload   # no user dict here, just the raw payload

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get("Authorization")

        if auth_header is None:
            return jsonify({"error": "Missing Authorzation header"}), 401

        if not auth_header.startswith("Bearer "):
            return jsonify({"error": "Invalid Authorization header format"}), 401

        token = auth_header.split(" ", 1)[1]

        try:
            current_user = decode_token(token)
            print("DECODED TOKEN:", current_user)
            print("SUB FIELD:", current_user.get("sub"))
        except ExpiredSignatureError as e:
            return jsonify({"Error": "Token has expired"}), 401
        except Exception as e:
            print("JWT decode error:", repr(e))
            return jsonify({"error": "Invalid token"}), 401

        user_id = current_user.get("sub")
        user = Users.query.get(user_id)

        if user is None:
            return jsonify({"error": "User not found"}), 404
        
        g.current_user = {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "created_at": user.created_at.isoformat(),
            "role": user.role
        }
        print("DEBUG current_user:", g.current_user, type(g.current_user))
        #internal_token = request.headers.get("X-Internal-Token")
        #if internal_token is None or internal_token != INTERNAL_SERVICE_TOKEN:
        #    return jsonify({"error": "internal token does not match"}), 401
        
        return f(*args, **kwargs)

    return decorated
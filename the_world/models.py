from .extensions import db
from flask import Blueprint
from datetime import datetime, timedelta

characters_bp = Blueprint("characters", __name__)

class Characters(db.Model):
    __tablename__ = "characters"

    id = db.Column(db.Integer, primary_key=True)
    race = db.Column(db.String, nullable=False)

class Users(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String, nullable=False, unique=True)
    email = db.Column(db.String, nullable=False, unique=True)
    password_hash = db.Column(db.String, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    # role = db.Column(db.String, nullable=False, default="user")





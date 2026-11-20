from .extensions import db
from flask import Blueprint
from datetime import datetime, timedelta



class Characters(db.Model):
    __tablename__ = "characters"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    race = db.Column(db.String, nullable=False)
    character_class = db.Column(db.String, nullable=True)
    name = db.Column(db.String, nullable=False)
    level = db.Column(db.Integer, nullable=False, default=1)
    gold = db.Column(db.Integer, nullable=False, default=0)
    user = db.relationship("Users", back_populates="characters")

class Users(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String, nullable=False, unique=True)
    email = db.Column(db.String, nullable=False, unique=True)
    password_hash = db.Column(db.String, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    role = db.Column(db.String, nullable=False, default="player")
    characters = db.relationship("Characters", back_populates="user")





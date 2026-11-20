
from flask import Blueprint, request, jsonify, current_app, g
from the_world.models import Characters
from the_world.extensions import db
from the_world.auth import token_required


characters_bp = Blueprint("characters", __name__)



@characters_bp.route("/characters", methods=["GET"])
@token_required
def get_characters():
    characters = Characters.query.filter(Characters.user_id == g.current_user["id"]).all()
    characters_list = [{"id": character.id, "race": character.race, "character_class": character.character_class, "name": character.name} for character in characters]
    print("CURRENT USER:", g.current_user)
    return jsonify(characters_list), 200

@characters_bp.route("/characters", methods=["POST"])
@token_required
def create_character():
    data = request.get_json()
    if not data or "race" not in data or "name" not in data:
        return jsonify({"error": "Missing required fields"}), 400
    owner_id = g.current_user["id"]
    character = Characters(
        user_id=owner_id,
        race=data["race"],
        character_class=data.get("character_class"),
        name=data["name"]
    )
    db.session.add(character)
    db.session.commit()
    return jsonify({"id": character.id, "race": character.race, "character_class": character.character_class, "name": character.name}), 201

@characters_bp.route("/characters/<int:character_id>", methods=["GET"])
@token_required
def get_character(character_id):
    character = Characters.query.filter(Characters.id == character_id, Characters.user_id == g.current_user["id"]).first()
    if not character:
        return jsonify({"error": "Character not found"}), 404
    return jsonify({"id": character.id, "race": character.race, "character_class": character.character_class, "name": character.name}), 200


@characters_bp.route("/characters/<int:character_id>", methods=["PATCH"])
@token_required
def update_character(character_id):
    character = Characters.query.filter(Characters.id == character_id, Characters.user_id == g.current_user["id"]).first()
    if not character:
        return jsonify({"error": "Character not found"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400

    if "race" in data:
        character.race = data["race"]
    if "character_class" in data:
        character.character_class = data["character_class"]
    if "name" in data:
        character.name = data["name"]

    db.session.commit()
    return jsonify({"id": character.id, "race": character.race, "character_class": character.character_class, "name": character.name}), 200

@characters_bp.route("/characters/<int:character_id>", methods=["DELETE"])
@token_required
def delete_character(character_id):
    character = Characters.query.filter(Characters.id == character_id, Characters.user_id == g.current_user["id"]).first()
    if not character:
        return jsonify({"error": "Character not found"}), 404

    db.session.delete(character)
    db.session.commit()
    return jsonify({"message": "Character deleted successfully"}), 200
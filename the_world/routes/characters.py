
from flask import Blueprint, request, jsonify, current_app, g
from the_world.models import Characters
from the_world.extensions import db
from the_world.auth import token_required


characters_bp = Blueprint("characters", __name__)



@characters_bp.route("/characters", methods=["GET"])
@token_required
def get_characters():
    characters = Characters.query.filter(Characters.user_id == g.current_user["id"]).order_by(Characters.id.asc())
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 10, type=int)
    if page is None or per_page is None:
            return jsonify({"error": "Missing pagination parameters"}), 400 
    else:
        if page < 1 or per_page < 1:
            return jsonify({"error": "Invalid pagination parameters"}), 400
        if per_page > 50:
            return jsonify({"error": "per_page cannot exceed 50"}), 400 
    total = characters.count()
    if total == 0:
        pages = 0
    else:
        pages = (total + per_page - 1) // per_page

    offset = (page - 1) * per_page
    page_characters = characters.offset(offset).limit(per_page).all()

    characters_list = [{"id": character.id, "race": character.race, "character_class": character.character_class, "name": character.name} for character in page_characters]
    response = {
        "characters": characters_list,
        "total": total,
        "pages": pages,
        "page": page,
        "per_page": per_page
    }
    print("CURRENT USER:", g.current_user)
    return jsonify(response), 200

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
    character = Characters.query.filter(Characters.id == character_id).first()
    if not character:
        return jsonify({"error": "Character not found"}), 404
    if character.user_id != g.current_user["id"]:
        return jsonify({"error": "Unauthorized access"}), 403

    return jsonify({"id": character.id, "race": character.race, "character_class": character.character_class, "name": character.name}), 200


@characters_bp.route("/characters/<int:character_id>", methods=["PATCH"])
@token_required
def update_character(character_id):
    character = Characters.query.filter(Characters.id == character_id).first()
    if not character:
        return jsonify({"error": "Character not found"}), 404
    if character.user_id != g.current_user["id"]:
        return jsonify({"error": "Unauthorized access"}), 403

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
    character = Characters.query.filter(Characters.id == character_id).first()
    if not character:
        return jsonify({"error": "Character not found"}), 404
    if character.user_id != g.current_user["id"]:
        return jsonify({"error": "Unauthorized access"}), 403
    db.session.delete(character)
    db.session.commit()
    return jsonify({"message": "Character deleted successfully"}), 200
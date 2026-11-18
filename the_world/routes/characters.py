
from flask import Blueprint, request, jsonify, current_app, g
from the_world.models import Characters
from the_world.extensions import db
from the_world.auth import token_required


characters_bp = Blueprint("characters", __name__)



@characters_bp.route("/characters", methods=["GET"])
@token_required
def get_characters():
    characters = Characters.query.all()
    characters_list = [{"id": character.id, "race": character.race} for character in characters]
    print("CURRENT USER:", g.current_user)
    return jsonify(characters_list), 200
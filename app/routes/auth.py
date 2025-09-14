from bson import ObjectId
from app.env_settings import users_collection
from flask_jwt_extended import jwt_required, get_jwt_identity, create_access_token
from werkzeug.security import generate_password_hash, check_password_hash
from flask import Blueprint, request, jsonify
# Import or define the User class
from app.models.user import User  # Adjust the import path as needed

auth_bp = Blueprint('auth_bp', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"message": "Username and password required"}), 400

    user = User(username, password)
    user_id = user.create()

    if user_id is None:
        return jsonify({"message": "User already exists"}), 409

    return jsonify({"message": "User registered successfully", "user_id": user_id}), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    user_id = User.verify(username, password)

    if not user_id:
        return jsonify({"message": "Invalid username or password"}), 401

    access_token = create_access_token(identity=user_id)
    return jsonify({"access_token": access_token}), 200


@auth_bp.route('/change-password', methods=['POST'])
@jwt_required()  # Requires valid access token
def change_password():
    data = request.get_json()
    old_password = data.get('old_password')
    new_password = data.get('new_password')

    user_id = get_jwt_identity()  # Get user ID from token

    # Find user in DB
    user = users_collection.find_one({"_id": ObjectId(user_id)})

    if not user or not check_password_hash(user['password'], old_password):
        return {"message": "Old password is incorrect"}, 401

    # Hash and update the new password
    hashed_new_password = generate_password_hash(new_password)
    users_collection.update_one(
        {"_id": ObjectId(user_id)},
        {"$set": {"password": hashed_new_password}}
    )

    return {"message": "Password changed successfully"}, 200

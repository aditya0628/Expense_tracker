from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from bson import ObjectId
from app.env_settings import expenses_collection
from app.services.classifier import classify_expense

expenses_bp = Blueprint('expenses_bp', __name__)

# Create a new expense
@expenses_bp.route('', methods=['POST'])
@jwt_required()
def add_expense():
    data = request.get_json()
    title = data.get('title')
    amount = data.get('amount')
    category = data.get('category')
    description = data.get('description', '')
    date = data.get('date')
    user_id = get_jwt_identity()

    if not amount:
        return jsonify({"msg": "Amount is required"}), 400
    #if catorgory not provided classify automatically
    if not category:
        category=classify_expense(description or title)

    expense = {
        "user_id": ObjectId(user_id),   # Store as ObjectId
        "title": title,
        "amount": amount,
        "category": category,
        "description": description,
        "date": date
    }

    inserted = expenses_collection.insert_one(expense)

    return jsonify({"msg": "Expense added", "expense_id": str(inserted.inserted_id)}), 201


# Get all expenses for the logged-in user
@expenses_bp.route('', methods=['GET'])
@jwt_required()
def get_expenses():
    user_id = get_jwt_identity()

    try:
        user_obj_id = ObjectId(user_id)
    except Exception:
        return jsonify({"msg": "Invalid user ID format"}), 400

    expenses = list(expenses_collection.find({"user_id": user_obj_id}))
    for expense in expenses:
        expense["_id"] = str(expense["_id"])
        expense["user_id"] = str(expense["user_id"])

    return jsonify(expenses), 200


# Update an existing expense
@expenses_bp.route('/<expense_id>', methods=['PUT'])
@jwt_required()
def update_expense(expense_id):
    data = request.get_json()
    user_id = get_jwt_identity()

    try:
        expense_obj_id = ObjectId(expense_id)
        user_obj_id = ObjectId(user_id)
    except Exception:
        return jsonify({"msg": "Invalid ID format"}), 400

    expense = expenses_collection.find_one({"_id": expense_obj_id, "user_id": user_obj_id})
    if not expense:
        return jsonify({"msg": "Expense not found"}), 404

    update_data = {}
    for field in ["title", "amount", "category", "description", "date"]:
        if field in data:
            update_data[field] = data[field]

    if update_data:
        expenses_collection.update_one(
            {"_id": expense_obj_id, "user_id": user_obj_id},
            {"$set": update_data}
        )
        return jsonify({"msg": "Expense updated"}), 200
    else:
        return jsonify({"msg": "No fields to update"}), 400


# Delete an expense
@expenses_bp.route('/<expense_id>', methods=['DELETE'])
@jwt_required()
def delete_expense(expense_id):
    user_id = get_jwt_identity()

    try:
        expense_obj_id = ObjectId(expense_id)
        user_obj_id = ObjectId(user_id)
    except Exception:
        return jsonify({"msg": "Invalid ID format"}), 400

    result = expenses_collection.delete_one({"_id": expense_obj_id, "user_id": user_obj_id})

    if result.deleted_count == 0:
        return jsonify({"msg": "Expense not found"}), 404
    else:
        return jsonify({"msg": "Expense deleted"}), 200

from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")

client = MongoClient(MONGO_URI)
db = client.expense_tracker

# Export commonly used collections
users_collection = db.users
expenses_collection = db.expenses
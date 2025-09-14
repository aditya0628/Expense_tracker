from werkzeug.security import generate_password_hash, check_password_hash
from app.env_settings import users_collection
from bson import ObjectId


class User:
    def __init__(self,username,password=None):
        self.username=username
        self.password=password

    def create(self):
        if users_collection.find_one({"username":self.username}):
            return None  # User already exists
        hashed_password=generate_password_hash(self.password)
        user_id=users_collection.insert_one({"username":self.username,"password":hashed_password}).inserted_id
        return str(user_id)
    
    @classmethod
    def verify(cls,username,password):
        user=users_collection.find_one({"username":username})
        if user and check_password_hash(user["password"],password):
            return str(user["_id"])
        return None
    
    



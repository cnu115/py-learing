from pymongo import MongoClient
from config import MONGODB_URL, DATABASE_NAME, COLLECTION_NAME
from bson.objectid import ObjectId

class MongoDB:
    def __init__(self):
        self.client = MongoClient(MONGODB_URL)
        self.db = self.client[DATABASE_NAME]
        self.collection = self.db[COLLECTION_NAME]
    
    def create(self, data):
        result = self.collection.insert_one(data)
        return str(result.inserted_id)
    
    def read_one(self, item_id):
        return self.collection.find_one({"_id": ObjectId(item_id)})
    
    def read_all(self):
        return list(self.collection.find())
    
    def update(self, item_id, data):
        result = self.collection.update_one(
            {"_id": ObjectId(item_id)},
            {"$set": data}
        )
        return result.modified_count
    
    def delete(self, item_id):
        result = self.collection.delete_one({"_id": ObjectId(item_id)})
        return result.deleted_count
    
    def close(self):
        self.client.close()

db = MongoDB()

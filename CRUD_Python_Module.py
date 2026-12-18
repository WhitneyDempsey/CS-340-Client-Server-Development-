# Example Python Code to Insert a Document 

from pymongo import MongoClient 
from pymongo.errors import PyMongoError

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, username: str, password: str): 
        
        # Connection variables
        USER = username
        PASS = password 
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
         
        # Initialize the MongoDB connection using supplied credentials.
        # Connect to the aac database and animals collection. 
        
        self.client = MongoClient(
            host=HOST,
            port=PORT,
            username=USER,
            password=PASS,
            authSource="admin"
        ) 
        self.database = self.client[DB] 
        self.collection = self.database[COL] 
            
    # Create method to implement the C in CRUD. 
    def create(self, data: dict) -> bool:
        # Insert a new document into the animals collection. 
        if not isinstance(data, dict) or not data:
            return False
        
        try: 
            result = self.collection.insert_one(data)
            return result.acknowledged
        except PyMongoError as error:
            print ("Error inserting document:", error)
            return False

    # Read method to implement the R un CRUD.
    def read(self, query: dict, limit: int = 0) -> list:
        # Find documents matching the search criteria.
        if not isinstance(query, dict):
            return []
        
        if not isinstance(limit, int) or limit < 0:
            return []
        
        try:
            results = self.collection.find(query).limit(limit)
            return list(results)
        except PyMongoError as error:
            print("Error reading documents:", error)
            return []
        
    # Update method to implement the U in CRUD.
    def update(self, query: dict, data: dict) -> int:
        # Validate the search criteria and update data. 
        if not isinstance(query, dict) or not query:
            return 0
        
        if not isinstance(data, dict) or not data:
            return 0 
        
        try: 
            result = self.collection.update_many(query, {"$set": data})
            return result.modified_count
        except PyMongoError as error:
            print("Error updating documents:", error)
            return 0
        
    # Delete method to implement the D in CRUD. 
    def delete(self, query: dict) -> int:
        # Validate the serach criteria. 
        if not isinstance(query, dict) or not query:
            return 0
        
        try: 
            result = self.collection.delete_many(query)
            return result.deleted_count
        except PyMongoError as error:
            print("Error deleting documents:", error)
            return 0 
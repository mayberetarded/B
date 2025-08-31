from pymongo import MongoClient

# Use a standard MongoDB connection string without SRV
# Replace with your actual MongoDB details
MONGODB_URI = 'mongodb://cybershareofficial:xagVsaMyGjfz2Vis@tablex.76cn5ex.mongodb.net:27017/main?retryWrites=true&w=majority'

try:
    # Connect to MongoDB with a longer timeout and direct connection
    client = MongoClient(
        MONGODB_URI,
        serverSelectionTimeoutMS=10000,  # 10 second timeout
        connectTimeoutMS=10000,
        socketTimeoutMS=10000
    )
    
    # Test the connection
    client.admin.command('ismaster')
    
    db = client['main']
    users = db['users']
    
    print("MongoDB connection established successfully!")
    
except Exception as e:
    print(f"MongoDB connection error: {e}")
    # Fallback to a simple in-memory storage for testing
    class FallbackDB:
        def __init__(self):
            self.users = {}
        
        def add_user(self, user_id):
            if user_id in self.users:
                return False
            else:
                self.users[user_id] = True
                return True
        
        def get_user(self, user_id):
            return user_id in self.users
        
        def remove_user(self, user_id):
            if user_id in self.users:
                del self.users[user_id]
                return True
            else:
                return False
    
    # Create fallback database
    fallback_db = FallbackDB()
    users = fallback_db


def add_user(user_id):
    try:
        if hasattr(users, 'find_one'):
            # Real MongoDB
            if users.find_one({'user_id': user_id}):
                return False
            else:
                users.insert_one({'user_id': user_id})
                return True
        else:
            # Fallback DB
            return users.add_user(user_id)
    except Exception as e:
        print(f"Error adding user: {e}")
        return False


def get_user(user_id):
    try:
        if hasattr(users, 'find_one'):
            # Real MongoDB
            return users.find_one({'user_id': str(user_id)}) is not None
        else:
            # Fallback DB
            return users.get_user(str(user_id))
    except Exception as e:
        print(f"Error getting user: {e}")
        return False


def remove_user(user_id):
    try:
        if hasattr(users, 'find_one'):
            # Real MongoDB
            if users.find_one({'user_id': user_id}):
                users.delete_one({'user_id': user_id})
                return True
            else:
                return False
        else:
            # Fallback DB
            return users.remove_user(user_id)
    except Exception as e:
        print(f"Error removing user: {e}")
        return False
from pymongo import MongoClient

# Connect to your local MongoDB (works with Compass)
client = MongoClient("mongodb://localhost:27017/")

# Select database and collection
db = client["lamport_simulation"]
simulation_collection = db["simulations"]

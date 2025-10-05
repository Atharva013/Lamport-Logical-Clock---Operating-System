# backend/models.py
from .db import simulation_collection
from bson import ObjectId

def save_simulation(doc: dict):
    """Insert simulation doc and return inserted id as string."""
    res = simulation_collection.insert_one(doc)
    return str(res.inserted_id)

def list_simulations(limit=50):
    docs = list(simulation_collection.find().sort("created_at", -1).limit(limit))
    for d in docs:
        d["_id"] = str(d["_id"])
    return docs

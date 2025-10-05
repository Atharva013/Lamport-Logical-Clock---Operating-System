# backend/app.py
from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime, timezone

from .logic import lamport_simulation
from .db import simulation_collection

app = Flask(__name__, static_folder='../frontend', static_url_path='')
CORS(app)

@app.route('/')
def index():
    # serve frontend/index.html
    return app.send_static_file('index.html')

@app.route('/simulate', methods=['POST'])
def simulate():
    payload = request.get_json() or {}
    num_processes = int(payload.get('num_processes', 3))
    num_rounds = int(payload.get('num_rounds', 5))

    # Run simulation
    sim_result = lamport_simulation(num_processes=num_processes, num_rounds=num_rounds)

    # Build document and insert in your 'simulations' collection
    sim_doc = {
        "num_processes": num_processes,
        "num_rounds": num_rounds,
        "result": sim_result,
       "created_at": datetime.now(timezone.utc).isoformat()
    }
    inserted = simulation_collection.insert_one(sim_doc)

    # convert ObjectId to string so jsonify works
    sim_doc["_id"] = str(inserted.inserted_id)
    return jsonify(sim_doc)

@app.route('/history', methods=['GET'])
def history():
    docs = list(simulation_collection.find().sort("created_at", -1).limit(50))
    for d in docs:
        d["_id"] = str(d["_id"])
    return jsonify(docs)

if __name__ == "__main__":
    app.run(debug=True)

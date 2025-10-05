🕒 Lamport Clock Simulation (with MongoDB Integration)...

This project is a web-based simulation of Lamport’s Logical Clock Algorithm, which is widely used in distributed systems to maintain a consistent ordering of events across multiple processes.

It helps visualize how logical timestamps are assigned and updated when events occur or messages are passed between distributed nodes.


⚙️ Features:

🧩 Simulates Lamport Clock Algorithm — shows how logical timestamps synchronize across processes.
📡 Message Passing Visualization — clearly displays send/receive event ordering.
💾 MongoDB Integration — stores simulation logs, timestamps, and process events in MongoDB (via Compass).
🌐 Interactive Web UI — built using HTML, CSS, and JavaScript for a smooth user experience.
🚀 Flask Backend API — handles simulation logic and communication with the database.
📊 Real-time Event Updates — visualize Lamport time increments as events occur.



🧠 Tech Stack:

Component	Technology
Frontend	HTML, CSS, JavaScript
Backend	    Python (Flask Framework)
Database	MongoDB (connected using PyMongo)
Logic	    Lamport Clock Simulation Algorithm
Tools	    MongoDB Compass, Postman (for testing APIs)


🧩 How It Works:

1) Each process maintains a logical clock.
2) When an event occurs, the clock is incremented.
3) When a message is sent, the timestamp is included.
4) On message receipt, the receiver updates its clock as max(local, received) + 1.
5) The simulation stores each step in MongoDB for analysis and retrieval.

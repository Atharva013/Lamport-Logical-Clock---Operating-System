# backend/logic.py
import random
from datetime import datetime

def lamport_simulation(num_processes=3, num_rounds=5):
    """
    Returns a dict:
    {
      "processes": { "P1": {"clock":.., "events":[...]}, ... },
      "events": [ ... global event list ordered by creation ... ]
    }
    Each event uses ISO timestamps (strings) so it's JSON-serializable.
    """
    processes = {f"P{i+1}": {"clock": 0, "events": []} for i in range(num_processes)}
    pending_messages = []
    global_events = []

    # We iterate in rounds to create interleaving of events
    for r in range(num_rounds):
        for pname in processes.keys():
            # Internal event
            processes[pname]["clock"] += 1
            ev_int = {
                "process": pname,
                "type": "internal",
                "lamport_time": processes[pname]["clock"],
                "time": datetime.utcnow().isoformat()
            }
            processes[pname]["events"].append(ev_int)
            global_events.append(ev_int)

            # Randomly decide to send a message (40% chance)
            if random.random() < 0.4:
                processes[pname]["clock"] += 1
                receiver = random.choice([p for p in processes.keys() if p != pname])
                msg = {"from": pname, "to": receiver, "timestamp": processes[pname]["clock"]}
                pending_messages.append(msg)

                ev_send = {
                    "process": pname,
                    "type": "send",
                    "to": receiver,
                    "lamport_time": processes[pname]["clock"],
                    "time": datetime.utcnow().isoformat()
                }
                processes[pname]["events"].append(ev_send)
                global_events.append(ev_send)

        # Deliver all pending messages (FIFO) before next round
        while pending_messages:
            msg = pending_messages.pop(0)
            recv = msg["to"]
            processes[recv]["clock"] = max(processes[recv]["clock"], msg["timestamp"]) + 1
            ev_recv = {
                "process": recv,
                "type": "receive",
                "from": msg["from"],
                "lamport_time": processes[recv]["clock"],
                "time": datetime.utcnow().isoformat()
            }
            processes[recv]["events"].append(ev_recv)
            global_events.append(ev_recv)

    return {"processes": processes, "events": global_events}

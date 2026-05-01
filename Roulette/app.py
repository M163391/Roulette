from flask import Flask, render_template, request, jsonify
import random
import string

app = Flask(__name__)

rooms = {}

def generate_room_id():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/create_room", methods=["POST"])
def create_room():
    room_id = generate_room_id()

    rooms[room_id] = {
        "players": [],
        "active": [],
        "numbers": [],
        "losing": [],
        "turn": 0,
        "started": False,
        "max_range": 0
    }

    return jsonify({"room_id": room_id})


@app.route("/join_room", methods=["POST"])
def join_room():
    data = request.json
    room_id = data.get("room_id")
    name = data.get("name")

    if room_id not in rooms:
        return jsonify({"error": "Room not found"})

    if name and name not in rooms[room_id]["players"]:
        rooms[room_id]["players"].append(name)

    return jsonify({
        "status": "joined",
        "players": rooms[room_id]["players"]
    })


@app.route("/start", methods=["POST"])
def start():
    data = request.json
    room_id = data.get("room_id")

    if room_id not in rooms:
        return jsonify({"error": "Room not found"})

    room = rooms[room_id]

    try:
        number_range = int(data.get("range"))
    except:
        return jsonify({"error": "Invalid range"})

    if number_range < 2:
        return jsonify({"error": "Range must be at least 2"})

    room["active"] = room["players"].copy()
    room["numbers"] = list(range(1, number_range + 1))
    room["max_range"] = number_range

    losing_count = max(1, len(room["players"]) // 2)
    room["losing"] = random.sample(room["numbers"], losing_count)

    room["turn"] = 0
    room["started"] = True

    return jsonify({
        "status": "game started",
        "players": room["active"]
    })


@app.route("/play", methods=["POST"])
def play():
    data = request.json
    room_id = data.get("room_id")

    if room_id not in rooms:
        return jsonify({"error": "Room not found"})

    room = rooms[room_id]

    if not room["started"]:
        return jsonify({"error": "Game not started"})

    if len(room["active"]) == 0:
        return jsonify({"error": "No players left"})

    try:
        choice = int(data.get("choice"))
    except:
        return jsonify({"error": "Invalid choice"})

    # ✅ proper validation (FIXED)
    if choice < 1 or choice > room["max_range"]:
        return jsonify({"error": "Number out of range"})

    if choice not in room["numbers"]:
        return jsonify({"error": "Number already used"})

    player = room["active"][room["turn"] % len(room["active"])]

    if choice in room["losing"]:
        result = f"{player} is OUT!"
        room["active"].remove(player)
    else:
        result = f"{player} is safe!"
        room["turn"] += 1

    room["numbers"].remove(choice)

    winner = None
    if len(room["active"]) == 1:
        winner = room["active"][0]
        room["started"] = False

    return jsonify({
        "result": result,
        "active": room["active"],
        "winner": winner,
        "current_player": player
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True, port=5001)
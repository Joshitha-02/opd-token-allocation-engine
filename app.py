from flask import Flask, request, jsonify
from data import doctors, slots
from token_service import allocate_token, cancel_token

app = Flask(__name__)

@app.route("/doctor", methods=["POST"])
def add_doctor():
    data = request.json
    doctors[data["id"]] = data
    return jsonify({"message": "Doctor added"})

@app.route("/slot", methods=["POST"])
def add_slot():
    data = request.json
    slots[data["id"]] = {
        "doctor_id": data["doctor_id"],
        "capacity": data["capacity"],
        "tokens": []
    }
    return jsonify({"message": "Slot created"})

@app.route("/token/book", methods=["POST"])
def book_token():
    data = request.json
    slot = slots[data["slot_id"]]

    token = {
        "id": data["token_id"],
        "type": data["type"]
    }

    success = allocate_token(slot, token)

    if success:
        return jsonify({"message": "Token allocated"})
    return jsonify({"message": "Slot full"}), 400

@app.route("/token/cancel", methods=["POST"])
def cancel():
    data = request.json
    cancel_token(slots[data["slot_id"]], data["token_id"])
    return jsonify({"message": "Token cancelled"})

if __name__ == "__main__":
    app.run(debug=True)

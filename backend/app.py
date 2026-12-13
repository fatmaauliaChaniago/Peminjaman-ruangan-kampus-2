import json
import os
from flask import Flask, jsonify, request
from flask_cors import CORS
from config import Config

Config.validate()
app = Flask(__name__)
app.config.from_object(Config)
CORS(app, origins=[Config.CORS_ORIGIN])

def load(name):
    with open(os.path.join(Config.DATA_DIR, f"{name}.json"), encoding="utf-8") as f:
        return json.load(f)

def save(name, data):
    with open(os.path.join(Config.DATA_DIR, f"{name}.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

@app.get("/api/rooms")
def list_rooms():
    return jsonify(load("rooms"))

@app.get("/api/bookings")
def list_bookings():
    return jsonify(load("bookings"))

@app.post("/api/bookings")
def create_booking():
    body = request.get_json(force=True)
    required = ["user_id", "room_id", "tanggal", "jam_mulai", "jam_selesai", "keperluan"]
    if any(k not in body for k in required):
        return jsonify({"error": "Data belum lengkap"}), 400

    bookings = load("bookings")
    # Validasi bentrok jadwal: ruangan, tanggal, dan jam yang beririsan
    for b in bookings:
        if (b["room_id"] == body["room_id"] and b["tanggal"] == body["tanggal"]
                and b["status_booking"] != "Selesai"
                and body["jam_mulai"] < b["jam_selesai"] and b["jam_mulai"] < body["jam_selesai"]):
            return jsonify({"error": "Jadwal bentrok dengan peminjaman lain"}), 409

    new_id = f"B{len(bookings) + 1:02d}"
    booking = {"booking_id": new_id, **{k: body[k] for k in required}, "status_booking": "Menunggu"}
    bookings.append(booking)
    save("bookings", bookings)
    return jsonify(booking), 201

if __name__ == "__main__":
    app.run(port=Config.PORT, debug=Config.APP_ENV == "development")

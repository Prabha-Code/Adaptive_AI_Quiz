from flask import Flask, request, jsonify
from flask_cors import CORS
import json
from model import next_difficulty, get_badge, predict_level

app = Flask(__name__)
CORS(app)

DB_FILE = "db.json"

def load_db():
    with open(DB_FILE, "r") as f:
        return json.load(f)

def save_db(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)

@app.route("/start-quiz", methods=["POST"])
def start_quiz():
    data = request.json
    user = {
        "name": data["name"],
        "department": data["department"],
        "year": data["year"],
        "level": data["level"],
        "current_difficulty": "easy",
        "score": 0,
        "total": 0,
        "history": []
    }

    db = load_db()
    db["users"].append(user)
    save_db(db)

    return jsonify({"message": "Quiz started", "user": user})

@app.route("/get-question", methods=["POST"])
def get_question():
    data = request.json
    difficulty = data["difficulty"]

    db = load_db()
    questions = db["questions"]

    for q in questions:
        if q["difficulty"] == difficulty:
            return jsonify(q)

    return jsonify({"error": "No question found"})

@app.route("/submit-answer", methods=["POST"])
def submit_answer():
    data = request.json
    user = data["user"]
    correct = data["correct"]

    user["total"] += 1

    if correct:
        user["score"] += 1

    user["current_difficulty"] = next_difficulty(
        user["current_difficulty"], correct
    )

    return jsonify(user)

@app.route("/result", methods=["POST"])
def result():
    user = request.json

    accuracy = (user["score"] / user["total"]) * 100 if user["total"] else 0

    badge = get_badge(accuracy)
    level = predict_level(accuracy)

    return jsonify({
        "score": user["score"],
        "accuracy": accuracy,
        "badge": badge,
        "predicted_level": level
    })

if __name__ == "__main__":
    app.run(debug=True)

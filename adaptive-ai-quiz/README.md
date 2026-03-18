# 🚀 Adaptive AI Quiz

A **production-style full-stack quiz application** with adaptive difficulty, profile-based tracking, smart badge system, and placement readiness prediction.

## 📁 Project Structure

```
adaptive-ai-quiz/
│
├── backend/
│   ├── server.py          # Flask API with 5 endpoints
│   ├── model.py           # ML/scoring logic
│   ├── db.json            # Question database
│
├── frontend/
│   ├── index.html         # Main UI
│   ├── app.js             # Frontend logic
│   ├── style.css          # Styling
│
└── README.md
```

---

## ✨ Features

✅ **Adaptive Difficulty** - Questions adjust based on performance
✅ **Profile-Based Quiz** - Tracks name, department, year, level
✅ **Score Tracking** - Records answers and accuracy
✅ **Badge System** - Expert/Advanced/Intermediate/Beginner
✅ **Prediction System** - Placement ready/Almost ready/Needs improvement
✅ **Working UI** - Clean, responsive frontend
✅ **CORS Enabled** - Backend ready for any frontend

---

## ▶️ Quick Start

### 1️⃣ Backend Setup

```bash
cd backend
pip install flask flask-cors
python server.py
```

Server runs on: `http://127.0.0.1:5000`

### 2️⃣ Frontend Setup

Open in browser:
```
frontend/index.html
```

Or use Live Server extension in VS Code.

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/start-quiz` | Initialize user profile |
| POST | `/get-question` | Fetch question by difficulty |
| POST | `/submit-answer` | Submit answer, update difficulty |
| POST | `/result` | Calculate final score & badge |

---

## 🎯 How It Works

1. **User enters profile** (name, department, year, level)
2. **Backend starts quiz** with "easy" difficulty
3. **Questions adapt**: correct answer → harder, wrong → easier
4. **After 5 questions**: final score, accuracy, badge, placement prediction
5. **Results saved** to `db.json`

---

## 📊 Badge System

| Badge | Condition |
|-------|-----------|
| Expert 🏆 | 90%+ accuracy |
| Advanced 🟣 | 75-89% accuracy |
| Intermediate 🔵 | 50-74% accuracy |
| Beginner 🟢 | <50% accuracy |

---

## 🚀 Placement Readiness

| Status | Condition |
|--------|-----------|
| Placement Ready | 80%+ accuracy |
| Almost Ready | 50-79% accuracy |
| Needs Improvement | <50% accuracy |

---

## 💡 Next Level Upgrades

Want to make this a **winning hackathon project**? Ask for:

- 🤖 AI question generation (OpenAI/Claude API)
- 📊 Dashboard with charts (Chart.js)
- ⚛️ Convert to React + MongoDB
- 🔐 Authentication system (JWT)
- 🔔 Notifications & email alerts
- 🎓 Leaderboard rankings
- 📱 Mobile responsive design

---

## 🛠️ Tech Stack

- **Backend**: Python, Flask, Flask-CORS
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Database**: JSON (easily upgradeable to MongoDB)

---

## 📝 License

MIT - Use freely!

---

**Ready to demo? Let's go! 🚀**

let user = null;

async function startQuiz() {
  const res = await fetch("http://127.0.0.1:5000/start-quiz", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      name: document.getElementById("name").value,
      department: document.getElementById("department").value,
      year: document.getElementById("year").value,
      level: document.getElementById("level").value
    })
  });

  const data = await res.json();
  user = data.user;

  document.getElementById("setup").style.display = "none";
  document.getElementById("quiz").style.display = "block";

  loadQuestion();
}

async function loadQuestion() {
  const res = await fetch("http://127.0.0.1:5000/get-question", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      difficulty: user.current_difficulty
    })
  });

  const q = await res.json();

  document.getElementById("question").innerText = q.question;

  const optionsDiv = document.getElementById("options");
  optionsDiv.innerHTML = "";

  q.options.forEach(opt => {
    const btn = document.createElement("button");
    btn.innerText = opt;
    btn.onclick = () => submitAnswer(opt === q.answer);
    optionsDiv.appendChild(btn);
  });
}

async function submitAnswer(correct) {
  const res = await fetch("http://127.0.0.1:5000/submit-answer", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({ user, correct })
  });

  user = await res.json();

  if (user.total >= 5) {
    showResult();
  } else {
    loadQuestion();
  }
}

async function showResult() {
  const res = await fetch("http://127.0.0.1:5000/result", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(user)
  });

  const data = await res.json();

  document.getElementById("quiz").style.display = "none";
  document.getElementById("result").style.display = "block";

  document.getElementById("result").innerHTML = `
    <h2>Score: ${data.score}</h2>
    <h3>Accuracy: ${data.accuracy.toFixed(2)}%</h3>
    <h3>Badge: ${data.badge}</h3>
    <h3>Status: ${data.predicted_level}</h3>
  `;
}

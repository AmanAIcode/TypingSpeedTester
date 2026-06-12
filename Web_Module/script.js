let startTime = 0;
let currentParagraph = "";

// Paragraphs
const easy = [
    "The quick brown fox jumps over the lazy dog.",
    "Typing is a useful skill.",
    "Practice makes perfect."
];

const medium = [
    "Coding improves logical thinking and problem solving.",
    "Typing speed increases with consistent practice.",
    "JavaScript powers most interactive websites."
];

const hard = [
    "Artificial intelligence is revolutionizing modern technology rapidly.",
    "Cybersecurity requires advanced knowledge and constant vigilance.",
    "Efficient algorithms significantly reduce computational time."
];

// Elements
const paragraphElem = document.getElementById("paragraph");
const typingInput = document.getElementById("typingInput");

const startBtn   = document.getElementById("startBtn");
const submitBtn  = document.getElementById("submitBtn");
const resetBtn   = document.getElementById("resetBtn");
const historyBtn = document.getElementById("historyBtn");
const themeBtn   = document.getElementById("themeBtn");

const wpmElem = document.getElementById("wpm");
const accuracyElem = document.getElementById("accuracy");
const bestScore = document.getElementById("bestScore");


// ---------------- START TEST ----------------
startBtn.onclick = function () {
    const difficulty = document.querySelector('input[name="difficulty"]:checked').value;

    if (difficulty === "easy") currentParagraph = easy[Math.floor(Math.random()*easy.length)];
    if (difficulty === "medium") currentParagraph = medium[Math.floor(Math.random()*medium.length)];
    if (difficulty === "hard") currentParagraph = hard[Math.floor(Math.random()*hard.length)];

    paragraphElem.textContent = currentParagraph;

    typingInput.disabled = false;
    typingInput.value = "";
    typingInput.focus();

    startTime = new Date().getTime();
};


// ---------------- SUBMIT TEST ----------------
submitBtn.onclick = function () {
    if (!startTime) return;

    const typed = typingInput.value.trim();
    const totalTime = (new Date().getTime() - startTime) / 1000;

    // WPM
    const words = typed.split(" ").length;
    const wpm = Math.round(words / (totalTime / 60));

    // Accuracy
    let correct = 0;
    for (let i = 0; i < typed.length; i++) {
        if (typed[i] === currentParagraph[i]) correct++;
    }
    const accuracy = Math.round((correct / currentParagraph.length) * 100);

    wpmElem.textContent = `WPM: ${wpm}`;
    accuracyElem.textContent = `Accuracy: ${accuracy}%`;

    // Save Best Score
    let best = localStorage.getItem("bestWPM") || 0;
    if (wpm > best) {
        localStorage.setItem("bestWPM", wpm);
        bestScore.textContent = `Best Score: ${wpm} WPM`;
    }

    saveToHistory(wpm, accuracy);

    startTime = 0;
};


// ---------------- RESET ----------------
resetBtn.onclick = function () {
    typingInput.value = "";
    paragraphElem.textContent = "Click Start Test to begin…";
    wpmElem.textContent = "WPM: 0";
    accuracyElem.textContent = "Accuracy: 0%";
};


// ---------------- DARK MODE ----------------
themeBtn.onclick = function () {
    document.body.classList.toggle("dark-mode");
};


// ---------------- HISTORY ----------------
function saveToHistory(wpm, accuracy) {
    let history = JSON.parse(localStorage.getItem("history")) || [];

    history.unshift({
        wpm: wpm,
        accuracy: accuracy,
        time: new Date().toLocaleString()
    });

    if (history.length > 10) history.pop();

    localStorage.setItem("history", JSON.stringify(history));
}

historyBtn.onclick = function () {
    const box = document.getElementById("historyBox");
    const list = document.getElementById("historyList");

    box.style.display = box.style.display === "none" ? "block" : "none";

    let history = JSON.parse(localStorage.getItem("history")) || [];
    list.innerHTML = "";

    if (history.length === 0) {
        list.innerHTML = "<li>No history yet.</li>";
        return;
    }

    history.forEach((h, i) => {
        list.innerHTML += `<li><b>${i + 1}.</b> WPM: ${h.wpm}, Accuracy: ${h.accuracy}% <br><small>${h.time}</small></li>`;
    });
};

# Web Design – HTML practical 70 (Final COPA Mini Project)
P = [
("Complete Mini Project: Online Examination System", "To develop a complete frontend Online Examination System using HTML, CSS and JavaScript.", [("online-exam.html", r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">

<title>COPA Online Examination System</title>

<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: Arial;
    background: #eef2f7;
}

header {
    background: #003566;
    color: white;
    padding: 18px;
    text-align: center;
}

.container {
    max-width: 850px;
    margin: 25px auto;
    padding: 15px;
}

.card {
    background: white;
    padding: 25px;
    border-radius: 12px;
    margin-bottom: 20px;
    box-shadow: 0 2px 10px #ddd;
}

input {
    width: 100%;
    padding: 12px;
    margin: 10px 0;
}

button {
    padding: 12px 20px;
    background: #003566;
    color: white;
    border: none;
    cursor: pointer;
    border-radius: 5px;
    margin: 5px;
}

button:hover {
    background: #ff8c00;
}

.timer {
    color: red;
    font-size: 22px;
    font-weight: bold;
}

.option {
    display: block;
    background: #eef2ff;
    padding: 14px;
    margin: 10px 0;
    cursor: pointer;
    border-radius: 5px;
}

.option input {
    width: auto;
    margin-right: 10px;
}

.palette button {
    width: 40px;
    padding: 10px;
}

.hidden {
    display: none;
}

.result {
    text-align: center;
}

@media(max-width:600px) {
    .card {
        padding: 15px;
    }
}
</style>
</head>

<body>

<header>
    <h1>COPA Online Examination System</h1>
    <p>Computer Based Test</p>
</header>

<div class="container">

<!-- LOGIN PAGE -->

<div class="card" id="login">

    <h2>Student Login</h2>

    <input type="text"
           id="studentName"
           placeholder="Enter Student Name">

    <input type="text"
           id="rollNumber"
           placeholder="Enter Roll Number">

    <button onclick="loginStudent()">
        Login
    </button>

</div>

<!-- DASHBOARD -->

<div class="card hidden" id="dashboard">

    <h2>Student Dashboard</h2>

    <p>Welcome, <span id="displayName"></span></p>

    <p>Roll Number: <span id="displayRoll"></span></p>

    <hr>

    <h3>Available Examination</h3>

    <p>Subject: HTML and CSS</p>
    <p>Total Questions: 5</p>
    <p>Duration: 5 Minutes</p>
    <p>Total Marks: 10</p>

    <button onclick="showInstructions()">
        Start Examination
    </button>

</div>

<!-- INSTRUCTIONS -->

<div class="card hidden" id="instructions">

    <h2>Examination Instructions</h2>

    <ol>
        <li>Read all questions carefully.</li>
        <li>Total 5 Questions.</li>
        <li>Each correct answer carries 2 marks.</li>
        <li>Wrong answer carries 0.5 negative marks.</li>
        <li>Unattempted question carries 0 marks.</li>
        <li>Exam duration is 5 minutes.</li>
        <li>Test will submit automatically when time ends.</li>
    </ol>

    <button onclick="startExam()">
        I Agree - Start Exam
    </button>

</div>

<!-- EXAM PAGE -->

<div class="card hidden" id="exam">

    <h2>HTML and CSS Examination</h2>

    <p>
        Student:
        <span id="examStudent"></span>
    </p>

    <p class="timer">
        Time Left: <span id="timer">05:00</span>
    </p>

    <hr>

    <p id="questionNumber"></p>

    <h3 id="question"></h3>

    <div id="options"></div>

    <button onclick="previousQuestion()">
        Previous
    </button>

    <button onclick="nextQuestion()">
        Next
    </button>

    <button onclick="submitExam()">
        Submit Exam
    </button>

    <h3>Question Palette</h3>

    <div class="palette" id="palette"></div>

</div>

<!-- RESULT PAGE -->

<div class="card hidden result" id="result">

    <h1>Examination Completed!</h1>

    <h2 id="resultName"></h2>

    <p id="resultRoll"></p>

    <hr>

    <h2 id="finalScore"></h2>

    <p id="correct"></p>

    <p id="wrong"></p>

    <p id="skipped"></p>

    <p id="percentage"></p>

    <h2 id="status"></h2>

    <button onclick="location.reload()">
        Restart System
    </button>

</div>

</div>

<script>

// QUESTION DATABASE

const questions = [

{
    q: "What does HTML stand for?",
    options: [
        "HyperText Markup Language",
        "HighText Machine Language",
        "HyperText Machine Language",
        "Home Tool Markup Language"
    ],
    answer: 0
},

{
    q: "Which tag is used for the largest heading?",
    options: ["<h6>", "<h1>", "<p>", "<head>"],
    answer: 1
},

{
    q: "Which CSS property changes background color?",
    options: ["font-color", "color", "background-color", "text"],
    answer: 2
},

{
    q: "Which language is used to make webpages interactive?",
    options: ["HTML", "CSS", "JavaScript", "SQL"],
    answer: 2
},

{
    q: "Which tag is used to insert an image?",
    options: ["<picture>", "<img>", "<src>", "<image>"],
    answer: 1
}

];

// VARIABLES

let student = "";
let roll = "";

let current = 0;

let answers = Array(questions.length).fill(null);

let time = 300;

let timerInterval;

let submitted = false;

// PAGE NAVIGATION

function showPage(pageId) {

    document.querySelectorAll(".container > .card")
        .forEach(function(page) {
            page.classList.add("hidden");
        });

    document.getElementById(pageId)
        .classList.remove("hidden");
}

// LOGIN

function loginStudent() {

    student = document.getElementById("studentName")
        .value.trim();

    roll = document.getElementById("rollNumber")
        .value.trim();

    if (student === "" || roll === "") {
        alert("Please enter your name and roll number.");
        return;
    }

    document.getElementById("displayName").textContent = student;

    document.getElementById("displayRoll").textContent = roll;

    showPage("dashboard");
}

// INSTRUCTIONS

function showInstructions() {
    showPage("instructions");
}

// START EXAM

function startExam() {

    showPage("exam");

    document.getElementById("examStudent").textContent =
        student;

    showQuestion();

    createPalette();

    timerInterval = setInterval(function() {

        if (submitted) return;

        let minutes = Math.floor(time / 60);

        let seconds = time % 60;

        document.getElementById("timer").textContent =
            String(minutes).padStart(2,"0") + ":" +
            String(seconds).padStart(2,"0");

        if (time <= 0) {
            submitExam();
            return;
        }

        time--;

    },1000);
}

// DISPLAY QUESTION

function showQuestion() {

    let q = questions[current];

    document.getElementById("questionNumber").textContent =
        "Question " + (current + 1) +
        " of " + questions.length;

    document.getElementById("question").textContent = q.q;

    let html = "";

    q.options.forEach(function(option,index) {

        html += `
        <label class="option">

            <input type="radio"
                   name="answer"
                   value="${index}"
                   ${answers[current] === index ? "checked" : ""}
                   onchange="saveAnswer(${index})">

            ${option}

        </label>`;

    });

    document.getElementById("options").innerHTML = html;

}

// SAVE ANSWER

function saveAnswer(value) {

    answers[current] = value;

    createPalette();
}

// NEXT QUESTION

function nextQuestion() {

    if (current < questions.length - 1) {

        current++;

        showQuestion();
    }
}

// PREVIOUS QUESTION

function previousQuestion() {

    if (current > 0) {

        current--;

        showQuestion();
    }
}

// QUESTION PALETTE

function createPalette() {

    let html = "";

    questions.forEach(function(q,index) {

        let color = answers[index] === null
            ? "#888" : "green";

        html += `
        <button
            style="background:${color}"
            onclick="goToQuestion(${index})">

            ${index + 1}

        </button>`;

    });

    document.getElementById("palette").innerHTML = html;
}

function goToQuestion(index) {

    current = index;

    showQuestion();
}

// SUBMIT EXAM

function submitExam() {

    if (submitted) return;

    submitted = true;

    clearInterval(timerInterval);

    let correctCount = 0;

    let wrongCount = 0;

    let skippedCount = 0;

    questions.forEach(function(q,index) {

        if (answers[index] === null) {

            skippedCount++;

        } else if (answers[index] === q.answer) {

            correctCount++;

        } else {

            wrongCount++;

        }

    });

    let score = (correctCount * 2) -
                (wrongCount * 0.5);

    let percentage = (score / 10) * 100;

    let resultStatus = correctCount >= 3
        ? "PASS" : "NEEDS IMPROVEMENT";

    // DISPLAY RESULT

    showPage("result");

    document.getElementById("resultName").textContent =
        "Student: " + student;

    document.getElementById("resultRoll").textContent =
        "Roll Number: " + roll;

    document.getElementById("finalScore").textContent =
        "Final Score: " + score.toFixed(2) + " / 10";

    document.getElementById("correct").textContent =
        "Correct Answers: " + correctCount;

    document.getElementById("wrong").textContent =
        "Wrong Answers: " + wrongCount;

    document.getElementById("skipped").textContent =
        "Unattempted: " + skippedCount;

    document.getElementById("percentage").textContent =
        "Percentage: " + percentage.toFixed(2) + "%";

    document.getElementById("status").textContent =
        "Result: " + resultStatus;

}

</script>

</body>
</html>''')], "Features: Student Login · Student Dashboard · Exam Instructions · MCQ Questions · Countdown Timer · Next / Previous Navigation · Question Palette · Negative Marking · Automatic Result Calculation · Result Summary · Restart Examination", ""),
]

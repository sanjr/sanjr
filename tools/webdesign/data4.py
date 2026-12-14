# Web Design – HTML practicals 64 to 70
P = [
("Create a Landing Page for Educational Website", "To design an educational website landing page.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Education Website</title>

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    font-family: Arial;
}

header {
    background: #003566;
    color: white;
    padding: 18px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
}

nav a {
    color: white;
    text-decoration: none;
    padding: 10px;
}

.hero {
    background: #eaf4ff;
    text-align: center;
    padding: 70px 20px;
}

.hero h1 {
    color: #003566;
    font-size: 36px;
}

button {
    background: #ff8c00;
    color: white;
    border: none;
    padding: 14px 25px;
    cursor: pointer;
}

.courses {
    display: grid;
    grid-template-columns: repeat(auto-fit,minmax(200px,1fr));
    gap: 20px;
    padding: 25px;
}

.card {
    padding: 25px;
    background: #f1f5f9;
    text-align: center;
    border-radius: 10px;
}

footer {
    background: #003566;
    color: white;
    text-align: center;
    padding: 20px;
}
</style>
</head>

<body>

<header>
    <h2>Learn Academy</h2>

    <nav>
        <a href="#home">Home</a>
        <a href="#courses">Courses</a>
        <a href="#contact">Contact</a>
    </nav>
</header>

<section class="hero" id="home">
    <h1>Learn New Skills Online</h1>
    <p>Improve your knowledge with practical learning.</p>

    <button onclick="location.href='#courses'">
        Explore Courses
    </button>
</section>

<h2 style="text-align:center;">Our Courses</h2>

<section class="courses" id="courses">

    <div class="card">
        <h2>HTML</h2>
        <p>Learn Website Structure.</p>
    </div>

    <div class="card">
        <h2>CSS</h2>
        <p>Learn Website Designing.</p>
    </div>

    <div class="card">
        <h2>JavaScript</h2>
        <p>Learn Web Programming.</p>
    </div>

</section>

<footer id="contact">
    <p>Email: info@learnacademy.com</p>
    <p>Copyright 2026 Learn Academy</p>
</footer>

</body>
</html>''')], "", ""),
("Create a Responsive ITI Website", "To create a responsive Industrial Training Institute website.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Government ITI Website</title>

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    font-family: Arial;
    background: #f1f5f9;
}

header {
    background: #003566;
    color: white;
    text-align: center;
    padding: 25px;
}

nav {
    background: #ff8c00;
    padding: 12px;
    text-align: center;
}

nav a {
    color: white;
    text-decoration: none;
    padding: 12px;
    display: inline-block;
}

.banner {
    background: #dbeafe;
    text-align: center;
    padding: 45px 15px;
}

.trades {
    display: grid;
    grid-template-columns: repeat(auto-fit,minmax(180px,1fr));
    gap: 15px;
    padding: 25px;
}

.card {
    background: white;
    padding: 20px;
    text-align: center;
    border-radius: 10px;
}

footer {
    background: #003566;
    color: white;
    text-align: center;
    padding: 20px;
}

@media(max-width:600px) {
    nav a {
        display: block;
    }
}
</style>
</head>

<body>

<header>
    <h1>Government Industrial Training Institute</h1>
    <h3>Belapur, Navi Mumbai</h3>
    <p>Skill Development Through Practical Training</p>
</header>

<nav>
    <a href="#home">Home</a>
    <a href="#about">About ITI</a>
    <a href="#trades">Trades</a>
    <a href="#admission">Admission</a>
    <a href="#contact">Contact</a>
</nav>

<section class="banner" id="home">
    <h1>Welcome to Government ITI</h1>
    <p>Learn Skills, Build Your Career.</p>
</section>

<section id="about" style="padding:20px;">
    <h2>About Our Institute</h2>
    <p>Our institute provides technical and
    vocational training to students.</p>
</section>

<h2 style="text-align:center;" id="trades">
    Our Trades
</h2>

<div class="trades">

    <div class="card">
        <h2>COPA</h2>
        <p>Computer Operator and Programming Assistant</p>
    </div>

    <div class="card">
        <h2>Fitter</h2>
        <p>Mechanical Training</p>
    </div>

    <div class="card">
        <h2>Welder</h2>
        <p>Welding Technology</p>
    </div>

    <div class="card">
        <h2>Turner</h2>
        <p>Machine Operation</p>
    </div>

</div>

<section id="admission" style="padding:20px;">
    <h2>Admission Information</h2>
    <p>Contact the institute for admission details.</p>
</section>

<footer id="contact">
    <h3>Contact Us</h3>
    <p>Government ITI Belapur, Navi Mumbai</p>
    <p>Email: info@example.com</p>
    <p>Copyright 2026</p>
</footer>

</body>
</html>''')], "", ""),
("Create a Digital Library Website Interface", "To create a digital library with book search functionality.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Digital Library</title>

<style>
body {
    font-family: Arial;
    background: #f1f5f9;
    margin: 0;
}

header {
    background: navy;
    color: white;
    text-align: center;
    padding: 25px;
}

input {
    width: 80%;
    max-width: 500px;
    padding: 12px;
    margin: 20px auto;
    display: block;
}

.books {
    display: grid;
    grid-template-columns: repeat(auto-fit,minmax(180px,1fr));
    gap: 15px;
    padding: 20px;
}

.book {
    background: white;
    padding: 20px;
    text-align: center;
    border-radius: 10px;
}

button {
    background: orange;
    padding: 10px;
    border: none;
    cursor: pointer;
}
</style>
</head>

<body>

<header>
    <h1>Digital Library</h1>
    <p>Read and Learn Online</p>
</header>

<input type="text" id="search"
       placeholder="Search Books..."
       onkeyup="searchBooks()">

<div class="books" id="bookList">

    <div class="book">
        <h3>HTML Basics</h3>
        <p>Author: John</p>
        <button onclick="openBook('HTML Basics')">View Book</button>
    </div>

    <div class="book">
        <h3>CSS Guide</h3>
        <p>Author: David</p>
        <button onclick="openBook('CSS Guide')">View Book</button>
    </div>

    <div class="book">
        <h3>JavaScript</h3>
        <p>Author: Smith</p>
        <button onclick="openBook('JavaScript')">View Book</button>
    </div>

    <div class="book">
        <h3>Python Programming</h3>
        <p>Author: Alex</p>
        <button onclick="openBook('Python Programming')">View Book</button>
    </div>

</div>

<script>
function searchBooks() {
    let input = document.getElementById("search")
        .value.toLowerCase();

    let books = document.querySelectorAll(".book");

    books.forEach(function(book) {
        let title = book.textContent.toLowerCase();

        book.style.display =
            title.includes(input) ? "block" : "none";
    });
}

function openBook(name) {
    alert("You selected: " + name);
}
</script>

</body>
</html>''')], "", ""),
("Create an Online Job Portal Interface", "To create a job portal displaying job vacancies and application forms.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Online Job Portal</title>

<style>
body {
    font-family: Arial;
    margin: 0;
    background: #eef2f7;
}

header {
    background: navy;
    color: white;
    text-align: center;
    padding: 25px;
}

.jobs {
    max-width: 700px;
    margin: auto;
    padding: 20px;
}

.job {
    background: white;
    padding: 20px;
    margin: 15px 0;
    border-radius: 10px;
}

button {
    background: orange;
    padding: 10px 20px;
    border: none;
    cursor: pointer;
}

input {
    width: 100%;
    padding: 12px;
    box-sizing: border-box;
    margin: 8px 0;
}
</style>
</head>

<body>

<header>
    <h1>Online Job Portal</h1>
    <p>Find Your Dream Job</p>
</header>

<div class="jobs">

    <h2>Latest Job Vacancies</h2>

    <div class="job">
        <h3>Computer Operator</h3>
        <p>Company: ABC Technologies</p>
        <p>Qualification: ITI COPA</p>
        <p>Location: Mumbai</p>
        <button onclick="apply('Computer Operator')">
            Apply Now
        </button>
    </div>

    <div class="job">
        <h3>Web Designer</h3>
        <p>Company: XYZ Solutions</p>
        <p>Qualification: HTML and CSS</p>
        <p>Location: Navi Mumbai</p>
        <button onclick="apply('Web Designer')">
            Apply Now
        </button>
    </div>

    <div class="job">
        <h3>Data Entry Operator</h3>
        <p>Company: Digital Services</p>
        <p>Qualification: Computer Knowledge</p>
        <p>Location: Panvel</p>
        <button onclick="apply('Data Entry Operator')">
            Apply Now
        </button>
    </div>

    <h2>Application Form</h2>

    <form onsubmit="submitApplication(event)">

        <input type="text" id="name"
               placeholder="Your Name" required>

        <input type="email" id="email"
               placeholder="Your Email" required>

        <input type="text" id="position"
               placeholder="Job Position" required>

        <button type="submit">Submit Application</button>

    </form>

    <p id="result"></p>

</div>

<script>
function apply(position) {
    document.getElementById("position").value = position;

    document.getElementById("name").focus();
}

function submitApplication(event) {
    event.preventDefault();

    document.getElementById("result").textContent =
        "Demo Application Submitted Successfully!";

    event.target.reset();
}
</script>

</body>
</html>''')], "", ""),
("Create a Student Result Display Webpage", "To display student marks, total, percentage and result using JavaScript.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
<title>Student Result System</title>

<style>
body {
    font-family: Arial;
    background: #eaf2ff;
    text-align: center;
    padding: 20px;
}

.container {
    background: white;
    max-width: 450px;
    margin: auto;
    padding: 25px;
    border-radius: 10px;
}

input {
    width: 90%;
    padding: 10px;
    margin: 8px;
}

button {
    background: navy;
    color: white;
    padding: 12px 25px;
    border: none;
}
</style>
</head>

<body>

<div class="container">

<h1>Student Result</h1>

<input type="text" id="name"
       placeholder="Student Name">

<input type="number" id="m1"
       placeholder="HTML Marks (out of 100)"
       min="0" max="100">

<input type="number" id="m2"
       placeholder="CSS Marks (out of 100)"
       min="0" max="100">

<input type="number" id="m3"
       placeholder="JavaScript Marks (out of 100)"
       min="0" max="100">

<button onclick="calculateResult()">
    Calculate Result
</button>

<div id="result"></div>

</div>

<script>
function calculateResult() {

    let name = document.getElementById("name").value;

    let m1 = Number(document.getElementById("m1").value);
    let m2 = Number(document.getElementById("m2").value);
    let m3 = Number(document.getElementById("m3").value);

    if (!name.trim() ||
        document.getElementById("m1").value === "" ||
        document.getElementById("m2").value === "" ||
        document.getElementById("m3").value === "") {
        alert("Please fill all fields.");
        return;
    }

    if ([m1,m2,m3].some(m => m < 0 || m > 100)) {
        alert("Marks must be between 0 and 100.");
        return;
    }

    let total = m1 + m2 + m3;
    let percentage = total / 3;

    let status =
        [m1,m2,m3].every(m => m >= 35)
        ? "PASS" : "FAIL";

    document.getElementById("result").innerHTML =
        "<h2>Result</h2>" +
        "<p>Name: " + name + "</p>" +
        "<p>Total: " + total + " / 300</p>" +
        "<p>Percentage: " + percentage.toFixed(2) + "%</p>" +
        "<h2>Result: " + status + "</h2>";
}
</script>

</body>
</html>''')], "", "विद्यार्थ्यांनी स्वतःचे नाव आणि वेगवेगळे Marks टाकून PASS आणि FAIL दोन्ही परिस्थिती तपासाव्यात."),
("Create a Complete Online Test Website using HTML, CSS and JavaScript", "To develop an online test application with MCQ questions, timer, question navigation, negative marking and instant result.", [("index.html", r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Online Test System</title>

<style>
* {
    box-sizing: border-box;
}

body {
    font-family: Arial;
    background: #edf2f7;
    margin: 0;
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
    padding: 20px;
}

.card {
    background: white;
    padding: 25px;
    border-radius: 10px;
    margin-bottom: 15px;
}

.timer {
    color: red;
    font-size: 22px;
    font-weight: bold;
}

.option {
    display: block;
    background: #f1f5f9;
    padding: 13px;
    margin: 10px 0;
    cursor: pointer;
    border-radius: 5px;
}

button {
    background: #003566;
    color: white;
    padding: 12px 20px;
    border: none;
    border-radius: 5px;
    cursor: pointer;
    margin: 5px;
}

button:hover {
    background: orange;
    color: black;
}

.palette button {
    width: 42px;
    padding: 10px;
}

#result {
    text-align: center;
}
</style>
</head>

<body>

<header>
    <h1>Online Test System</h1>
    <p>Computer Based Test - COPA</p>
</header>

<div class="container">

<div class="card">

    <h2>Test Instructions</h2>

    <p>Total Questions: 5</p>
    <p>Time Duration: 5 Minutes</p>
    <p>Correct Answer: +2 Marks</p>
    <p>Wrong Answer: -0.5 Marks</p>
    <p>Unattempted: 0 Marks</p>

    <button onclick="startTest()">Start Test</button>

</div>

<div class="card" id="test" style="display:none">

    <h2>Online Examination</h2>

    <p class="timer">
        Time Left: <span id="timer">05:00</span>
    </p>

    <hr>

    <p id="questionNumber"></p>

    <h3 id="question"></h3>

    <div id="options"></div>

    <hr>

    <button onclick="previous()">Previous</button>

    <button onclick="next()">Next</button>

    <button onclick="submitTest()">Submit Test</button>

    <h3>Question Palette</h3>

    <div class="palette" id="palette"></div>

</div>

<div class="card" id="result" style="display:none"></div>

</div>

<script>
const questions = [
    {
        q: "What is HTML?",
        options: [
            "Programming Language",
            "Markup Language",
            "Database",
            "Operating System"
        ],
        answer: 1
    },
    {
        q: "Which tag creates a hyperlink?",
        options: ["<p>", "<img>", "<a>", "<h1>"],
        answer: 2
    },
    {
        q: "Which CSS property changes text color?",
        options: ["font", "color", "background", "style"],
        answer: 1
    },
    {
        q: "Which language adds interactivity to webpages?",
        options: ["HTML", "CSS", "JavaScript", "SQL"],
        answer: 2
    },
    {
        q: "Which tag is used for a table row?",
        options: ["<td>", "<tr>", "<th>", "<table>"],
        answer: 1
    }
];

let current = 0;
let answers = Array(questions.length).fill(null);
let time = 300;
let clock;
let submitted = false;

function startTest() {
    document.getElementById("test").style.display = "block";

    document.querySelector(".container > .card").style.display = "none";

    showQuestion();
    createPalette();

    clock = setInterval(function() {

        if (submitted) return;

        let min = Math.floor(time / 60);
        let sec = time % 60;

        document.getElementById("timer").textContent =
            String(min).padStart(2,"0") + ":" +
            String(sec).padStart(2,"0");

        if (time <= 0) {
            submitTest();
            return;
        }

        time--;

    },1000);
}

function showQuestion() {

    let q = questions[current];

    document.getElementById("questionNumber").textContent =
        "Question " + (current + 1) + " of " + questions.length;

    document.getElementById("question").textContent = q.q;

    let html = "";

    q.options.forEach(function(option,index) {

        html += `
        <label class="option">
        <input type="radio" name="answer"
        value="${index}"
        ${answers[current] === index ? "checked" : ""}
        onchange="saveAnswer(${index})">
        ${option}
        </label>`;

    });

    document.getElementById("options").innerHTML = html;

}

function saveAnswer(value) {
    answers[current] = value;
    createPalette();
}

function createPalette() {

    let html = "";

    questions.forEach(function(q,index) {

        let color = answers[index] === null
            ? "#888" : "green";

        html += `
        <button style="background:${color}"
        onclick="goTo(${index})">
        ${index+1}
        </button>`;

    });

    document.getElementById("palette").innerHTML = html;
}

function goTo(index) {
    current = index;
    showQuestion();
}

function next() {
    if (current < questions.length - 1) {
        current++;
        showQuestion();
    }
}

function previous() {
    if (current > 0) {
        current--;
        showQuestion();
    }
}

function submitTest() {

    if (submitted) return;

    submitted = true;
    clearInterval(clock);

    let correct = 0;
    let wrong = 0;
    let skipped = 0;

    questions.forEach(function(q,index) {

        if (answers[index] === null) {
            skipped++;
        }
        else if (answers[index] === q.answer) {
            correct++;
        }
        else {
            wrong++;
        }

    });

    let marks = (correct * 2) - (wrong * 0.5);

    document.getElementById("test").style.display = "none";

    let result = document.getElementById("result");

    result.style.display = "block";

    result.innerHTML = `
        <h1>Test Completed!</h1>
        <h2>Final Result</h2>
        <p>Correct Answers: ${correct}</p>
        <p>Wrong Answers: ${wrong}</p>
        <p>Unattempted: ${skipped}</p>
        <h2>Final Score: ${marks} / 10</h2>
        <button onclick="location.reload()">Restart Test</button>
    `;
}
</script>

</body>
</html>''')], "", "Questions ची संख्या 5 वरून 10 करा.\nTest Time 5 मिनिटांऐवजी 10 मिनिटे करा.\nCorrect Answer साठी 1 Mark द्या.\nWrong Answer साठी 0.25 Negative Marking ठेवा."),
]

# Web Design – HTML practicals 54 to 63
P = [
("Create a Login Page with Attractive UI", "To design a modern login interface.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Login Page</title>

<style>
body {
    font-family: Arial;
    background: linear-gradient(120deg,#0077b6,#03045e);
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 100vh;
    margin: 0;
}

.login {
    background: white;
    padding: 35px;
    width: 300px;
    border-radius: 12px;
}

input {
    width: 100%;
    padding: 12px;
    margin: 10px 0;
    box-sizing: border-box;
}

button {
    width: 100%;
    padding: 12px;
    background: orange;
    border: none;
    cursor: pointer;
}
</style>
</head>

<body>

<div class="login">

    <h2>Student Login</h2>

    <form onsubmit="loginUser(event)">

        <input type="email"
               id="email"
               placeholder="Email Address"
               required>

        <input type="password"
               id="password"
               placeholder="Password"
               required>

        <button type="submit">Login</button>

    </form>

    <p id="message"></p>

</div>

<script>
function loginUser(event) {
    event.preventDefault();

    document.getElementById("message").textContent =
    "Demo Login Form Submitted Successfully!";
}
</script>

</body>
</html>''')], "हा फक्त Frontend Demo आहे. प्रत्यक्ष Login Authentication साठी सुरक्षित Backend आवश्यक आहे.", ""),
("Create a Responsive Registration Form", "To design a registration form using HTML and CSS.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Registration Form</title>

<style>
body {
    font-family: Arial;
    background: #eaf2f8;
}

.form-box {
    background: white;
    max-width: 500px;
    margin: 30px auto;
    padding: 25px;
    border-radius: 10px;
}

input, select, textarea {
    width: 100%;
    padding: 12px;
    margin: 8px 0 15px;
    box-sizing: border-box;
}

button {
    background: navy;
    color: white;
    padding: 12px;
    width: 100%;
    border: none;
}
</style>
</head>

<body>

<div class="form-box">

<h1>Student Registration</h1>

<form onsubmit="registerStudent(event)">

    <label>Full Name</label>
    <input type="text" required>

    <label>Email</label>
    <input type="email" required>

    <label>Mobile Number</label>
    <input type="tel" pattern="[0-9]{10}" required>

    <label>Date of Birth</label>
    <input type="date" required>

    <label>Trade</label>
    <select required>
        <option value="">Select Trade</option>
        <option>COPA</option>
        <option>Fitter</option>
        <option>Electrician</option>
    </select>

    <label>Address</label>
    <textarea rows="4"></textarea>

    <button type="submit">Register</button>

</form>

<p id="result"></p>

</div>

<script>
function registerStudent(event) {
    event.preventDefault();

    document.getElementById("result").textContent =
    "Registration Form Submitted Successfully!";
}
</script>

</body>
</html>''')], "", ""),
("Create an Online Examination Interface", "To design an online examination interface with questions and timer.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
<title>Online Examination</title>

<style>
body {
    font-family: Arial;
    background: #f1f5f9;
    padding: 20px;
}

.exam {
    max-width: 650px;
    margin: auto;
    background: white;
    padding: 25px;
    border-radius: 10px;
}

.timer {
    color: red;
    font-size: 22px;
    font-weight: bold;
}

button {
    padding: 10px 20px;
    background: navy;
    color: white;
    border: none;
    cursor: pointer;
}
</style>
</head>

<body>

<div class="exam">

<h1>Online Examination</h1>

<p class="timer">
Time Left: <span id="timer">05:00</span>
</p>

<form id="examForm">

<h3>1. What does HTML stand for?</h3>

<input type="radio" name="q1" value="a">
HyperText Markup Language<br>

<input type="radio" name="q1" value="b">
HighText Machine Language<br>

<input type="radio" name="q1" value="c">
HyperText Machine Language<br>

<h3>2. Which tag is used for the largest heading?</h3>

<input type="radio" name="q2" value="a">
&lt;h6&gt;<br>

<input type="radio" name="q2" value="b">
&lt;h1&gt;<br>

<input type="radio" name="q2" value="c">
&lt;p&gt;<br>

<br>

<button type="button" onclick="submitExam()">
Submit Exam
</button>

</form>

<h2 id="result"></h2>

</div>

<script>
let time = 300;
let submitted = false;

let clock = setInterval(function() {

    if (submitted) return;

    let min = Math.floor(time / 60);
    let sec = time % 60;

    document.getElementById("timer").textContent =
    String(min).padStart(2,"0") + ":" +
    String(sec).padStart(2,"0");

    if (time <= 0) {
        submitExam();
        return;
    }

    time--;

}, 1000);

function submitExam() {

    if (submitted) return;

    submitted = true;
    clearInterval(clock);

    let score = 0;

    let q1 = document.querySelector(
        'input[name="q1"]:checked'
    );

    let q2 = document.querySelector(
        'input[name="q2"]:checked'
    );

    if (q1 && q1.value === "a") score++;
    if (q2 && q2.value === "b") score++;

    document.getElementById("result").textContent =
    "Your Score: " + score + " / 2";
}
</script>

</body>
</html>''')], "", ""),
("Create an Online Quiz Application", "To create an interactive MCQ quiz using HTML, CSS and JavaScript.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Online Quiz</title>

    <style>
        body {
            font-family: Arial;
            background: #eaf2ff;
        }

        .quiz {
            background: white;
            max-width: 550px;
            margin: 40px auto;
            padding: 25px;
            border-radius: 12px;
        }

        button {
            background: navy;
            color: white;
            padding: 12px 20px;
            border: none;
            cursor: pointer;
        }

        .option {
            display: block;
            padding: 10px;
            margin: 8px;
            background: #eef2ff;
        }
    </style>
</head>
<body>

<div class="quiz">
    <h1>HTML Quiz</h1>

    <h3 id="question"></h3>

    <div id="options"></div>

    <p id="message"></p>

    <button onclick="nextQuestion()">Next</button>

    <h3 id="score"></h3>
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
        q: "Which tag creates a paragraph?",
        options: ["<h1>", "<br>", "<p>", "<img>"],
        answer: 2
    },
    {
        q: "Which tag inserts an image?",
        options: ["<image>", "<img>", "<pic>", "<src>"],
        answer: 1
    }
];

let current = 0;
let marks = 0;
let selected = false;

function showQuestion() {
    selected = false;

    let q = questions[current];

    document.getElementById("question").textContent =
        "Q" + (current + 1) + ". " + q.q;

    let html = "";

    q.options.forEach((option, index) => {
        html += `
        <label class="option">
            <input type="radio" name="answer"
                   value="${index}">
            ${option}
        </label>`;
    });

    document.getElementById("options").innerHTML = html;
    document.getElementById("message").textContent = "";
}

function nextQuestion() {
    if (selected) return;

    let answer = document.querySelector(
        'input[name="answer"]:checked'
    );

    if (!answer) {
        alert("Please select an answer.");
        return;
    }

    selected = true;

    if (Number(answer.value) === questions[current].answer) {
        marks++;
    }

    current++;

    if (current < questions.length) {
        showQuestion();
    } else {
        document.querySelector(".quiz").innerHTML =
            "<h1>Quiz Completed!</h1>" +
            "<h2>Your Score: " + marks + "/" +
            questions.length + "</h2>" +
            "<button onclick='location.reload()'>Restart Quiz</button>";
    }
}

showQuestion();
</script>

</body>
</html>''')], "", ""),
("Create a Student Dashboard", "To design a student dashboard displaying profile, courses and performance.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Student Dashboard</title>

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    font-family: Arial;
    background: #f1f5f9;
}

.sidebar {
    width: 220px;
    background: #123456;
    color: white;
    height: 100vh;
    position: fixed;
    padding: 20px;
}

.sidebar a {
    display: block;
    color: white;
    padding: 15px 5px;
    text-decoration: none;
}

.sidebar a:hover {
    background: #245580;
}

.main {
    margin-left: 220px;
    padding: 25px;
}

.cards {
    display: grid;
    grid-template-columns: repeat(3,1fr);
    gap: 15px;
}

.card {
    background: white;
    padding: 25px;
    border-radius: 10px;
    box-shadow: 0 2px 8px #ddd;
}

.card h2 {
    color: #0077b6;
}

@media(max-width:650px) {
    .sidebar {
        position: static;
        width: 100%;
        height: auto;
    }

    .main {
        margin-left: 0;
    }

    .cards {
        grid-template-columns: 1fr;
    }
}
</style>
</head>

<body>

<div class="sidebar">
    <h2>Student Panel</h2>
    <a href="#home">Dashboard</a>
    <a href="#courses">My Courses</a>
    <a href="#tests">Online Tests</a>
    <a href="#results">Results</a>
    <a href="#profile">My Profile</a>
</div>

<div class="main" id="home">

    <h1>Welcome, Rahul!</h1>
    <p>Student Dashboard</p>

    <div class="cards">
        <div class="card">
            <h2>5</h2>
            <p>My Courses</p>
        </div>

        <div class="card">
            <h2>12</h2>
            <p>Tests Completed</p>
        </div>

        <div class="card">
            <h2>85%</h2>
            <p>Average Score</p>
        </div>
    </div>

    <h2 id="courses">My Courses</h2>

    <div class="card">
        <h3>HTML & CSS</h3>
        <p>Course Progress: 80%</p>
        <progress value="80" max="100"></progress>
    </div>

    <div class="card">
        <h3>JavaScript</h3>
        <p>Course Progress: 60%</p>
        <progress value="60" max="100"></progress>
    </div>

    <h2 id="tests">Online Tests</h2>
    <div class="card">
        <p>HTML Practice Test</p>
        <button onclick="alert('Demo Test Started')">
            Start Test
        </button>
    </div>

    <h2 id="results">Results</h2>
    <div class="card">
        <p>Last Test Score: 85/100</p>
    </div>

    <h2 id="profile">My Profile</h2>
    <div class="card">
        <p>Name: Rahul Patil</p>
        <p>Trade: COPA</p>
        <p>Email: rahul@example.com</p>
    </div>

</div>

</body>
</html>''')], "", ""),
("Create an E-Commerce Product Listing Page", "To display products with prices and shopping buttons.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Online Shopping</title>

<style>
body {
    font-family: Arial;
    margin: 0;
    background: #f5f5f5;
}

header {
    background: navy;
    color: white;
    padding: 20px;
    text-align: center;
}

.products {
    display: grid;
    grid-template-columns: repeat(auto-fit,minmax(200px,1fr));
    gap: 20px;
    padding: 25px;
}

.product {
    background: white;
    padding: 20px;
    text-align: center;
    border-radius: 10px;
}

.product img {
    width: 100%;
    height: 150px;
    object-fit: contain;
}

.price {
    color: green;
    font-weight: bold;
}

button {
    background: orange;
    border: none;
    padding: 12px;
    cursor: pointer;
}
</style>
</head>

<body>

<header>
    <h1>My Online Store</h1>
    <p>Shopping Made Easy</p>
</header>

<h2 style="text-align:center;">Our Products</h2>

<div class="products">

    <div class="product">
        <img src="laptop.jpg" alt="Laptop">
        <h3>Laptop</h3>
        <p class="price">₹45000</p>
        <button onclick="addToCart('Laptop',45000)">
            Add to Cart
        </button>
    </div>

    <div class="product">
        <img src="mouse.jpg" alt="Mouse">
        <h3>Mouse</h3>
        <p class="price">₹500</p>
        <button onclick="addToCart('Mouse',500)">
            Add to Cart
        </button>
    </div>

    <div class="product">
        <img src="keyboard.jpg" alt="Keyboard">
        <h3>Keyboard</h3>
        <p class="price">₹1000</p>
        <button onclick="addToCart('Keyboard',1000)">
            Add to Cart
        </button>
    </div>

</div>

<h2 id="cart" style="text-align:center;">
    Cart Items: 0 | Total: ₹0
</h2>

<script>
let count = 0;
let total = 0;

function addToCart(name, price) {
    count++;
    total += price;

    document.getElementById("cart").textContent =
        "Cart Items: " + count + " | Total: ₹" + total;

    alert(name + " added to cart!");
}
</script>

</body>
</html>''')], "laptop.jpg, mouse.jpg आणि keyboard.jpg या Images HTML फाईलच्या त्याच Folder मध्ये ठेवा.", ""),
("Create a Shopping Cart Interface", "To create a shopping cart with quantity, price and total calculation.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
<title>Shopping Cart</title>

<style>
body {
    font-family: Arial;
    background: #eef2f7;
    padding: 20px;
}

.cart {
    background: white;
    max-width: 600px;
    margin: auto;
    padding: 25px;
    border-radius: 10px;
}

.item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid #ddd;
    padding: 15px 0;
    gap: 10px;
}

button {
    padding: 7px 12px;
    cursor: pointer;
}

.total {
    color: green;
    font-size: 24px;
}
</style>
</head>

<body>

<div class="cart">

<h1>Shopping Cart</h1>

<div class="item">
    <span>Laptop - ₹45000</span>
    <div>
        <button onclick="changeQty(0,-1)">-</button>
        <span id="q0">1</span>
        <button onclick="changeQty(0,1)">+</button>
    </div>
</div>

<div class="item">
    <span>Mouse - ₹500</span>
    <div>
        <button onclick="changeQty(1,-1)">-</button>
        <span id="q1">1</span>
        <button onclick="changeQty(1,1)">+</button>
    </div>
</div>

<div class="item">
    <span>Keyboard - ₹1000</span>
    <div>
        <button onclick="changeQty(2,-1)">-</button>
        <span id="q2">1</span>
        <button onclick="changeQty(2,1)">+</button>
    </div>
</div>

<h2 class="total" id="total"></h2>

<button onclick="checkout()">Checkout</button>

</div>

<script>
const prices = [45000,500,1000];
let quantities = [1,1,1];

function calculateTotal() {
    let total = 0;

    quantities.forEach((qty,index) => {
        total += qty * prices[index];
        document.getElementById("q"+index).textContent = qty;
    });

    document.getElementById("total").textContent =
        "Grand Total: ₹" + total.toLocaleString("en-IN");
}

function changeQty(index,change) {
    quantities[index] += change;

    if (quantities[index] < 1) {
        quantities[index] = 1;
    }

    calculateTotal();
}

function checkout() {
    alert("Demo Checkout. Total: " +
        document.getElementById("total").textContent);
}

calculateTotal();
</script>

</body>
</html>''')], "", ""),
("Responsive Image Gallery with Hover Effects", "To create an image gallery with CSS hover effects.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hover Image Gallery</title>

<style>
body {
    font-family: Arial;
    text-align: center;
    background: #eee;
}

.gallery {
    display: grid;
    grid-template-columns: repeat(auto-fit,minmax(200px,1fr));
    gap: 15px;
    padding: 20px;
}

.gallery img {
    width: 100%;
    height: 220px;
    object-fit: cover;
    border-radius: 10px;
    transition: transform 0.4s, opacity 0.4s;
}

.gallery img:hover {
    transform: scale(1.06);
    opacity: 0.75;
}
</style>
</head>

<body>

<h1>My Photo Gallery</h1>

<div class="gallery">

    <img src="image1.jpg" alt="Photo 1">
    <img src="image2.jpg" alt="Photo 2">
    <img src="image3.jpg" alt="Photo 3">
    <img src="image4.jpg" alt="Photo 4">
    <img src="image5.jpg" alt="Photo 5">
    <img src="image6.jpg" alt="Photo 6">

</div>

</body>
</html>''')], "image1.jpg ते image6.jpg या Images HTML फाईलच्या त्याच Folder मध्ये ठेवा.", ""),
("Create a Website with CSS Animation", "To demonstrate CSS animations using keyframes.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
<title>CSS Animation</title>

<style>
body {
    text-align: center;
    font-family: Arial;
}

.box {
    width: 100px;
    height: 100px;
    background: orange;
    margin: 100px auto;

    animation: moveBox 3s infinite alternate;
}

@keyframes moveBox {
    0% {
        transform: translateX(-100px);
        background: orange;
    }

    50% {
        background: blue;
        border-radius: 50%;
    }

    100% {
        transform: translateX(100px);
        background: red;
    }
}
</style>
</head>

<body>

<h1>CSS Animation Example</h1>

<div class="box"></div>

<p>The box moves and changes its shape and color.</p>

</body>
</html>''')], "", ""),
("CSS Transitions and Transformations", "To demonstrate transition and transform properties.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
<title>CSS Transform</title>

<style>
body {
    text-align: center;
    font-family: Arial;
}

.box {
    width: 150px;
    height: 150px;
    background: steelblue;
    color: white;
    margin: 100px auto;
    display: flex;
    align-items: center;
    justify-content: center;

    transition: all 1s ease;
}

.box:hover {
    transform: rotate(45deg) scale(1.2);
    background: orange;
}
</style>
</head>

<body>

<h1>CSS Transform and Transition</h1>

<div class="box">
    Hover Me
</div>

<p>Move the mouse over the box.</p>

</body>
</html>''')], "", ""),
]

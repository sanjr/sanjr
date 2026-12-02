/* COPA Live Practice – ready-made practical programs (HTML/CSS/JS and Python) */
window.COPA_PRACTICALS = [
  /* ===================== FULL CODE STRUCTURE (starting point for every new program) ===================== */
  { id: "s1", lang: "web", cat: "html", title: "Full Code Structure – HTML + CSS + JS",
    html: `<!DOCTYPE html>
<html lang="en">
<head>
    <!-- 1. Page information -->
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="My first complete web page">
    <meta name="author" content="Your Name">
    <title>My Web Page</title>

    <!-- 2. Link the CSS file -->
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <!-- 3. Header with navigation -->
    <header class="site-header">
        <h1 class="logo">COPA Lab</h1>
        <nav>
            <a href="#home">Home</a>
            <a href="#about">About</a>
            <a href="#contact">Contact</a>
        </nav>
    </header>

    <!-- 4. Main content -->
    <main>
        <section id="home" class="card">
            <h2>Welcome</h2>
            <p>This page has the full structure: <b>HTML</b> for content,
               <b>CSS</b> for design and <b>JavaScript</b> for actions.</p>
            <button id="btnHello" class="btn">Click Me</button>
            <p id="message"></p>
        </section>

        <section id="about" class="card">
            <h2>About</h2>
            <ul>
                <li>HTML – structure of the page</li>
                <li>CSS – colours, fonts and layout</li>
                <li>JavaScript – events and logic</li>
            </ul>
        </section>

        <section id="contact" class="card">
            <h2>Contact</h2>
            <form id="contactForm">
                <label for="name">Name</label>
                <input type="text" id="name" placeholder="Enter your name" required>
                <button type="submit" class="btn">Send</button>
            </form>
        </section>
    </main>

    <!-- 5. Footer -->
    <footer class="site-footer">
        <p>&copy; 2026 COPA Lab. All rights reserved.</p>
    </footer>

    <!-- 6. Link the JavaScript file (at the end of body) -->
    <script src="script.js"></script>
</body>
</html>`,
    css: `/* ===== 1. Variables (colours used on the whole page) ===== */
:root {
    --primary: #1554e0;
    --dark: #0b1f4d;
    --light: #f3f6fc;
    --radius: 12px;
}

/* ===== 2. Reset ===== */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

/* ===== 3. Base styles ===== */
body {
    font-family: Arial, Helvetica, sans-serif;
    background: var(--light);
    color: #222;
    line-height: 1.6;
}

/* ===== 4. Header & navigation ===== */
.site-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 14px 24px;
    background: var(--dark);
    color: #fff;
}
.site-header nav a {
    color: #fff;
    text-decoration: none;
    margin-left: 16px;
}
.site-header nav a:hover {
    color: #ffc21a;
}

/* ===== 5. Main content ===== */
main {
    max-width: 900px;
    margin: 24px auto;
    padding: 0 16px;
}
.card {
    background: #fff;
    padding: 20px;
    margin-bottom: 16px;
    border-radius: var(--radius);
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.08);
}
.card h2 {
    color: var(--primary);
    margin-bottom: 8px;
}
.card ul {
    padding-left: 20px;
}

/* ===== 6. Form & button ===== */
input {
    display: block;
    width: 100%;
    padding: 10px;
    margin: 6px 0 12px;
    border: 1px solid #ccc;
    border-radius: 8px;
}
.btn {
    background: var(--primary);
    color: #fff;
    border: none;
    padding: 10px 20px;
    border-radius: 8px;
    cursor: pointer;
}
.btn:hover {
    opacity: 0.9;
}

/* ===== 7. Footer ===== */
.site-footer {
    text-align: center;
    padding: 14px;
    background: var(--dark);
    color: #ccc;
}

/* ===== 8. Responsive (mobile) ===== */
@media (max-width: 600px) {
    .site-header {
        flex-direction: column;
        gap: 8px;
    }
}`,
    js: `// ===== 1. Strict mode (helps to find mistakes) =====
"use strict";

// ===== 2. Variables / constants =====
const siteName = "COPA Lab";
let clickCount = 0;

// ===== 3. Functions =====
function showMessage(text) {
    document.getElementById("message").textContent = text;
}

function greet(name) {
    return "Hello " + name + ", welcome to " + siteName + "!";
}

// ===== 4. Events (run code when the user does something) =====
document.getElementById("btnHello").addEventListener("click", function () {
    clickCount++;
    showMessage("Button clicked " + clickCount + " time(s)");
    console.log("Clicked:", clickCount);
});

document.getElementById("contactForm").addEventListener("submit", function (event) {
    event.preventDefault();            // stop the page from reloading
    const name = document.getElementById("name").value.trim();
    alert(greet(name));
    this.reset();
});

// ===== 5. Code that runs when the page loads =====
console.log(siteName + " is ready");`
  },
  /* ===================== WEB : HTML ===================== */
  { id: "w1", lang: "web", cat: "html", title: "My First Web Page",
    html: `<!-- Headings, paragraph, bold, italic -->
<h1>Welcome to COPA</h1>
<h2>Computer Operator &amp; Programming Assistant</h2>
<p>This is my <b>first</b> web page made in <i>HTML</i>.</p>
<p>(A+B)<sup>2</sup> = A<sup>2</sup> + 2AB + B<sup>2</sup></p>
<p>Water formula: H<sub>2</sub>O</p>
<hr>
<p>Made by: <u>Your Name</u></p>`,
    css: `body { font-family: Arial, sans-serif; background: #fff8f0; padding: 20px; }
h1 { color: #e44d26; }
h2 { color: #264de4; }`, js: "" },
  { id: "w2", lang: "web", cat: "html", title: "Ordered & Unordered List",
    html: `<h2>COPA Modules</h2>
<ol type="1">
  <li>Computer Fundamentals</li>
  <li>Windows OS</li>
  <li>MS Word</li>
  <li>MS Excel</li>
</ol>

<h2>Input Devices</h2>
<ul type="square">
  <li>Keyboard</li>
  <li>Mouse</li>
  <li>Scanner</li>
</ul>`,
    css: `body { font-family: Arial; padding: 20px; }
li { padding: 4px; }
ol li { color: #1554e0; }
ul li { color: #18a957; }`, js: "" },
  { id: "w3", lang: "web", cat: "html", title: "Table – Student Marks",
    html: `<h2>Student Marks</h2>
<table border="1" cellpadding="8" cellspacing="0">
  <tr>
    <th>Roll No</th><th>Name</th><th>Theory</th><th>Practical</th><th>Total</th>
  </tr>
  <tr><td>1</td><td>Ram</td><td>87</td><td>90</td><td>177</td></tr>
  <tr><td>2</td><td>Sham</td><td>68</td><td>88</td><td>156</td></tr>
  <tr><td>3</td><td>Vijay</td><td>90</td><td>98</td><td>188</td></tr>
  <tr>
    <td colspan="4" align="right"><b>Class Average</b></td><td>173.6</td>
  </tr>
</table>`,
    css: `body { font-family: Arial; padding: 20px; }
table { border-collapse: collapse; }
th { background: #107c41; color: white; }
tr:nth-child(even) { background: #e8f5ee; }`, js: "" },
  { id: "w4", lang: "web", cat: "html", title: "Student Registration Form",
    html: `<h2>Admission Form – ITI COPA</h2>
<form>
  <label>Full Name:</label><br>
  <input type="text" placeholder="Enter your name"><br><br>

  <label>Gender:</label>
  <input type="radio" name="g"> Male
  <input type="radio" name="g"> Female<br><br>

  <label>Trade:</label>
  <select>
    <option>COPA</option>
    <option>Fitter</option>
    <option>Electrician</option>
  </select><br><br>

  <input type="checkbox"> I agree to the rules<br><br>
  <input type="submit" value="Submit">
  <input type="reset" value="Clear">
</form>`,
    css: `body { font-family: Arial; padding: 20px; background: #f3f6fc; }
form { background: white; padding: 20px; border-radius: 10px; width: 300px; }
input[type=text], select { width: 100%; padding: 8px; }
input[type=submit] { background: #1554e0; color: white; border: 0; padding: 8px 16px; }`, js: "" },
  { id: "w5", lang: "web", cat: "html", title: "Image, Hyperlink & Email Link",
    html: `<h2>Image and Links</h2>
<img src="assets/img/modules/m10.jpg" alt="big boat" width="300" height="169">
<p><a href="https://nimi.gov.in" target="_blank">Visit NIMI</a></p>
<p><a href="mailto:student@example.com">Send me an Email</a></p>
<p><a href="#bottom">Go to bottom</a></p>
<p id="bottom">This is the bottom of the page.</p>`,
    css: `body { font-family: Arial; padding: 20px; }
img { border: 3px solid #e44d26; border-radius: 8px; }
a { color: #1554e0; font-weight: bold; }`, js: "" },
  /* ===================== WEB : CSS ===================== */
  { id: "w6", lang: "web", cat: "css", title: "CSS Box Model & Colours",
    html: `<div class="box">Content</div>
<p class="note">Margin → Border → Padding → Content</p>`,
    css: `body { font-family: Arial; padding: 20px; }
.box {
  width: 200px;
  padding: 20px;          /* inside space  */
  border: 6px solid #7b3fe4;
  margin: 30px;           /* outside space */
  background-color: #f0e8ff;
  color: #7b3fe4;
  text-align: center;
  font-size: 22px;
}
.note { color: gray; }`, js: "" },
  { id: "w7", lang: "web", cat: "css", title: "Profile Card with Flexbox",
    html: `<div class="card">
  <div class="avatar">R</div>
  <div>
    <h3>Rahul Patil</h3>
    <p>ITI COPA Trainee • 2025-26</p>
    <button>Follow</button>
  </div>
</div>`,
    css: `body { font-family: Arial; background: #eef2f9; display: flex; justify-content: center; padding: 40px; }
.card { display: flex; gap: 16px; align-items: center; background: white; padding: 20px; border-radius: 16px; box-shadow: 0 8px 24px rgba(0,0,0,.12); }
.avatar { width: 70px; height: 70px; border-radius: 50%; background: #ffc21a; display: flex; align-items: center; justify-content: center; font-size: 30px; font-weight: bold; }
h3 { margin: 0; }
button { background: #1554e0; color: white; border: 0; padding: 8px 18px; border-radius: 20px; cursor: pointer; }
button:hover { background: #0f45c2; }`, js: "" },
  /* ===================== WEB : JavaScript ===================== */
  { id: "w8", lang: "web", cat: "js", title: "JS – Alert, Prompt & Confirm",
    html: `<h2>Pop-up Boxes</h2>
<button onclick="showAlert()">Alert</button>
<button onclick="askName()">Prompt</button>
<button onclick="askConfirm()">Confirm</button>
<p id="out"></p>`,
    css: `body { font-family: Arial; padding: 20px; }
button { padding: 8px 14px; margin: 4px; }`,
    js: `function showAlert() {
  alert("Welcome to COPA!");
}
function askName() {
  var name = prompt("Enter your name");
  document.getElementById("out").innerHTML = "Hello, " + name;
}
function askConfirm() {
  var ok = confirm("Do you want to continue?");
  console.log("You clicked:", ok);
}` },
  { id: "w9", lang: "web", cat: "js", title: "JS – Simple Calculator",
    html: `<h2>Calculator</h2>
<input id="a" type="number" value="10">
<input id="b" type="number" value="3"><br><br>
<button onclick="calc('+')">+</button>
<button onclick="calc('-')">−</button>
<button onclick="calc('*')">×</button>
<button onclick="calc('/')">÷</button>
<button onclick="calc('%')">%</button>
<h3>Result: <span id="r">-</span></h3>`,
    css: `body { font-family: Arial; padding: 20px; }
input { width: 90px; padding: 6px; }
button { width: 44px; height: 40px; font-size: 18px; margin: 2px; }`,
    js: `function calc(op) {
  var a = Number(document.getElementById("a").value);
  var b = Number(document.getElementById("b").value);
  var r;
  switch (op) {
    case "+": r = a + b; break;
    case "-": r = a - b; break;
    case "*": r = a * b; break;
    case "/": r = a / b; break;
    case "%": r = a % b; break;   // remainder
  }
  document.getElementById("r").innerHTML = r;
  console.log(a + " " + op + " " + b + " = " + r);
}` },
  { id: "w10", lang: "web", cat: "js", title: "JS – Change Colour (DOM Events)",
    html: `<h2 id="title">Click a colour</h2>
<button onclick="paint('#ffe0e0')">Red</button>
<button onclick="paint('#e0ffe8')">Green</button>
<button onclick="paint('#e0ecff')">Blue</button>
<p>Screen width: <b id="w"></b> px</p>`,
    css: `body { font-family: Arial; padding: 20px; transition: background .4s; }`,
    js: `function paint(c) {
  document.body.style.backgroundColor = c;
  document.getElementById("title").innerHTML = "Colour: " + c;
}
document.getElementById("w").innerHTML = screen.width;` },
  { id: "w11", lang: "web", cat: "js", title: "JS – Array Sort, Join & Loop",
    html: `<h2>Array Programs</h2>
<p id="o1"></p><p id="o2"></p><ul id="list"></ul>`,
    css: `body { font-family: Arial; padding: 20px; }`,
    js: `var trade = ["Fitter", "COPA", "Electrician", "Welder"];
trade.sort();
document.getElementById("o1").innerHTML = "Sorted: " + trade.join(", ");

var marks = [87, 45, 90, 32, 68];
var total = 0;
for (var i = 0; i < marks.length; i++) {
  total = total + marks[i];
}
document.getElementById("o2").innerHTML = "Total = " + total + ", Average = " + (total / marks.length);

trade.forEach(function (t) {
  document.getElementById("list").innerHTML += "<li>" + t + "</li>";
});
console.log(trade);` },
  { id: "w12", lang: "web", cat: "js", title: "JS – Multiplication Table",
    html: `<h2>Table of <input id="n" type="number" value="5" style="width:60px"> <button onclick="table()">Show</button></h2>
<pre id="t"></pre>`,
    css: `body { font-family: Arial; padding: 20px; }
pre { font-size: 18px; color: #1554e0; }`,
    js: `function table() {
  var n = Number(document.getElementById("n").value);
  var s = "";
  for (var i = 1; i <= 10; i++) {
    s += n + " x " + i + " = " + (n * i) + "\\n";
  }
  document.getElementById("t").innerHTML = s;
}
table();` },

  /* ===================== PYTHON ===================== */
  { id: "s2", lang: "python", cat: "py", title: "Python – Full Program Structure",
    py: `"""
Program : Student Result
Author  : Your Name
About   : Full structure of a Python program –
          imports, constants, functions, main() and the entry point.
"""

# ===== 1. Import modules =====
import math

# ===== 2. Constants (values that do not change) =====
PASS_MARKS = 40
SUBJECTS = ["Theory", "Practical", "Employability"]


# ===== 3. Functions (small, reusable blocks of code) =====
def read_marks():
    """Ask the marks of every subject and return them as a list."""
    marks = []
    for subject in SUBJECTS:
        value = int(input("Enter marks of " + subject + ": "))
        marks.append(value)
    return marks


def calculate(marks):
    """Return total, percentage and result."""
    total = sum(marks)
    percentage = total / len(marks)
    result = "PASS" if min(marks) >= PASS_MARKS else "FAIL"
    return total, percentage, result


def show_report(name, marks, total, percentage, result):
    """Print a neat marksheet."""
    print("-" * 32)
    print("Name :", name)
    for subject, mark in zip(SUBJECTS, marks):
        print(f"{subject:<15} {mark:>5}")
    print("-" * 32)
    print(f"{'Total':<15} {total:>5}")
    print(f"{'Percentage':<15} {percentage:>5.2f}")
    print(f"{'Result':<15} {result:>5}")
    print("Rounded up %  :", math.ceil(percentage))


# ===== 4. Main function (the program starts here) =====
def main():
    name = input("Enter student name: ")
    marks = read_marks()
    total, percentage, result = calculate(marks)
    show_report(name, marks, total, percentage, result)


# ===== 5. Entry point =====
if __name__ == "__main__":
    main()
`, stdin: "Rahul\n78\n85\n64\n" },
  { id: "p1", lang: "python", cat: "py", title: "Python – Hello World & print()",
    py: `# My first Python program
print("Hello COPA!")
print("Welcome to", "Python", sep=" - ")
print(10 + 20)
print("Power:", 2 ** 3)
print('%x, %X' % (15, 15))` },
  { id: "p2", lang: "python", cat: "py", title: "Python – Add Two Numbers (input)",
    py: `# Type the numbers in the INPUT box (one per line) or in the pop-up
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Sum =", a + b)
print("Difference =", a - b)
print("Product =", a * b)`, stdin: "25\n17" },
  { id: "p3", lang: "python", cat: "py", title: "Python – Result with if / elif / else",
    py: `marks = int(input("Enter marks out of 100: "))

if marks >= 75:
    print("Distinction")
elif marks >= 60:
    print("First Class")
elif marks >= 40:
    print("PASS")
else:
    print("FAIL")`, stdin: "68" },
  { id: "p4", lang: "python", cat: "py", title: "Python – Multiplication Table (for loop)",
    py: `n = int(input("Table of: "))
for i in range(1, 11):
    print(n, "x", i, "=", n * i)`, stdin: "7" },
  { id: "p5", lang: "python", cat: "py", title: "Python – Sum of Digits (while loop)",
    py: `num = int(input("Enter a number: "))
total = 0
while num > 0:
    digit = num % 10
    total = total + digit
    num = num // 10
print("Sum of digits =", total)`, stdin: "12345" },
  { id: "p6", lang: "python", cat: "py", title: "Python – List Operations",
    py: `lst = ['Python', 'Java', 'C++']
lst.append('SQL')          # add at end
lst.insert(1, 'HTML')      # add at index 1
print(lst)
print("Length:", len(lst))
lst.pop()                  # remove last
lst.sort()
print("Sorted:", lst)
print("First:", lst[0], " Last:", lst[-1])` },
  { id: "p7", lang: "python", cat: "py", title: "Python – Dictionary (Student Marks)",
    py: `students = {"Ram": 87, "Sham": 35, "Vijay": 90}
students["Sneha"] = 72        # add new key
for name, marks in students.items():
    result = "PASS" if marks >= 40 else "FAIL"
    print(name, ":", marks, "-", result)

print("john" in students)
del students["Sham"]
print(students)` },
  { id: "p8", lang: "python", cat: "py", title: "Python – Factorial using Function",
    py: `def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

num = int(input("Enter a number: "))
print("Factorial of", num, "is", factorial(num))`, stdin: "5" },
  { id: "p9", lang: "python", cat: "py", title: "Python – String Operations",
    py: `s = "hello copa"
print(s.upper())
print(s.title())
print(len(s))
print(s[0:5])
print(s.replace("copa", "python"))
c = 0
for ch in s:
    if ch != "l":
        c = c + 1
print("Letters except l:", c)` },
  { id: "p10", lang: "python", cat: "py", title: "Python – Area of Circle (math)",
    py: `import math
r = float(input("Enter radius: "))
area = math.pi * r * r
print("Area of circle = %.2f" % area)
print("Circumference =", round(2 * math.pi * r, 2))`, stdin: "7" },
  { id: "p11", lang: "python", cat: "py", title: "Python – Prime Number Check",
    py: `n = int(input("Enter a number: "))
if n < 2:
    print(n, "is not prime")
else:
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            print(n, "is not prime")
            break
    else:
        print(n, "is a prime number")`, stdin: "29" },
  { id: "p12", lang: "python", cat: "py", title: "Python – Class & Object",
    py: `class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def result(self):
        return "PASS" if self.marks >= 40 else "FAIL"

s1 = Student("Rahul", 78)
s2 = Student("Amit", 32)
for s in [s1, s2]:
    print(s.name, s.marks, s.result())` }
];

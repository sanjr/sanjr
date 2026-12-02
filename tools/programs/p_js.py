# JavaScript – 50 programs, basic → advanced.  (level, title, description, html, css, js)
# Console programs print with console.log – the output panel shows the console.
B, I, A = 1, 2, 3
CON = "<h3>Open the Console below to see the output ⬇</h3>"
P = [
(B, "Hello World and console.log", "Print messages to the console.", CON, "", """console.log("Hello, World!");
console.log("Welcome to COPA JavaScript");
console.log(10 + 20);
console.log("Sum of 5 and 7 is", 5 + 7);"""),
(B, "Variables – let, const, var", "Store values in variables.", CON, "", """let name = "Amit";        // can change
const trade = "COPA";     // cannot change
var age = 18;             // old style

console.log("Name :", name);
console.log("Trade:", trade);
console.log("Age  :", age);

name = "Neha";            // let can be changed
console.log("New name:", name);"""),
(B, "Data Types and typeof", "Number, string, boolean, undefined, null, object and array.", CON, "", """console.log(typeof 25);          // number
console.log(typeof 3.14);        // number
console.log(typeof "COPA");      // string
console.log(typeof true);        // boolean
let x;
console.log(typeof x);           // undefined
console.log(typeof null);        // object (a known JS quirk)
console.log(typeof { a: 1 });    // object
console.log(Array.isArray([1, 2, 3]));  // true"""),
(B, "Arithmetic Operators", "+ − × ÷ remainder, power, ++ and --.", CON, "", """let a = 17, b = 5;
console.log("a + b =", a + b);
console.log("a - b =", a - b);
console.log("a * b =", a * b);
console.log("a / b =", a / b);
console.log("a % b =", a % b);     // remainder
console.log("a ** 2 =", a ** 2);   // power
a++;
console.log("a after a++ =", a);"""),
(B, "Template Strings", "Insert variables in text with backticks ` `.", CON, "", """const name = "Rahul";
const marks = 87;
const total = 100;
console.log(`Student: ${name}`);
console.log(`Marks  : ${marks} / ${total}`);
console.log(`Percent: ${(marks / total) * 100}%`);
console.log(`Result : ${marks >= 40 ? "PASS" : "FAIL"}`);"""),
(B, "if...else – Even or Odd", "Check whether a number is even or odd.", CON, "", """const numbers = [4, 7, 10, 13];
for (const n of numbers) {
  if (n % 2 === 0) {
    console.log(n + " is Even");
  } else {
    console.log(n + " is Odd");
  }
}"""),
(B, "else if – Grade Calculator", "Give a grade from the percentage.", CON, "", """function grade(p) {
  if (p >= 75) return "A (Distinction)";
  else if (p >= 60) return "B (First class)";
  else if (p >= 50) return "C (Second class)";
  else if (p >= 40) return "D (Pass)";
  else return "F (Fail)";
}
[92, 68, 55, 41, 30].forEach(p => console.log(p + "% →", grade(p)));"""),
(B, "switch – Day Name", "Show the day name from a number.", CON, "", """function dayName(n) {
  switch (n) {
    case 1: return "Monday";
    case 2: return "Tuesday";
    case 3: return "Wednesday";
    case 4: return "Thursday";
    case 5: return "Friday";
    case 6: return "Saturday";
    case 7: return "Sunday";
    default: return "Invalid day";
  }
}
for (let i = 1; i <= 8; i++) console.log(i, dayName(i));"""),
(B, "for Loop – 1 to 10", "Repeat code a fixed number of times.", CON, "", """for (let i = 1; i <= 10; i++) {
  console.log(i);
}
let line = "";
for (let i = 2; i <= 20; i += 2) line += i + " ";
console.log("Even numbers:", line);"""),
(B, "while Loop – Sum of Digits", "Add the digits of a number.", CON, "", """let num = 45872;
let sum = 0;
const original = num;
while (num > 0) {
  sum += num % 10;          // last digit
  num = Math.floor(num / 10); // remove last digit
}
console.log("Sum of digits of", original, "=", sum);"""),
(B, "do...while Loop", "Runs at least once, then checks the condition.", CON, "", """let i = 1;
do {
  console.log("Count:", i);
  i++;
} while (i <= 5);

let n = 100;
do {
  console.log("This runs once even though n > 10");
} while (n < 10);"""),
(B, "Multiplication Table", "Print the table of a number on the page.", """<h2>Table of <input id="n" type="number" value="7" style="width:60px"></h2>
<pre id="out"></pre>""", "pre { font-size: 18px; }", """function show() {
  const n = Number(document.getElementById("n").value);
  let text = "";
  for (let i = 1; i <= 10; i++) text += `${n} x ${i} = ${n * i}\\n`;
  document.getElementById("out").textContent = text;
}
document.getElementById("n").addEventListener("input", show);
show();"""),
(B, "Functions – Area of Circle", "Create and call a function with parameters.", CON, "", """function areaOfCircle(radius) {
  return Math.PI * radius * radius;
}
function areaOfRectangle(l, w) {
  return l * w;
}
console.log("Circle r=7     :", areaOfCircle(7).toFixed(2));
console.log("Rectangle 5x8  :", areaOfRectangle(5, 8));"""),
(B, "Arrow Functions", "Short way to write functions.", CON, "", """const square = n => n * n;
const add = (a, b) => a + b;
const greet = name => `Hello ${name}!`;
const isAdult = age => age >= 18;

console.log(square(9));
console.log(add(15, 27));
console.log(greet("Neha"));
console.log(isAdult(16), isAdult(21));"""),
(B, "Arrays – push, pop, shift, unshift", "Add and remove items in an array.", CON, "", """let subjects = ["Word", "Excel"];
subjects.push("PowerPoint");    // add at end
console.log(subjects);
subjects.unshift("Windows");    // add at start
console.log(subjects);
subjects.pop();                 // remove last
console.log(subjects);
subjects.shift();               // remove first
console.log(subjects, "length =", subjects.length);"""),
(B, "Array – Sum and Average", "Loop through marks and find total, average, highest.", CON, "", """const marks = [78, 92, 65, 88, 71];
let total = 0;
for (const m of marks) total += m;
console.log("Marks  :", marks.join(", "));
console.log("Total  :", total);
console.log("Average:", (total / marks.length).toFixed(2));
console.log("Highest:", Math.max(...marks));
console.log("Lowest :", Math.min(...marks));"""),
(B, "String Methods", "length, toUpperCase, slice, replace, split and more.", CON, "", """const s = "Computer Operator";
console.log(s.length);
console.log(s.toUpperCase());
console.log(s.toLowerCase());
console.log(s.slice(0, 8));
console.log(s.indexOf("Operator"));
console.log(s.replace("Operator", "Programmer"));
console.log(s.split(" "));
console.log("  hello  ".trim() + "!");
console.log(s.includes("put"));"""),
(B, "Objects", "Store related data as key: value pairs.", CON, "", """const student = {
  name: "Pooja",
  roll: 12,
  trade: "COPA",
  marks: { theory: 82, practical: 90 }
};
console.log(student.name);
console.log(student["trade"]);
console.log("Practical:", student.marks.practical);
student.city = "Pune";               // add a property
for (const key in student) console.log(key, "→", student[key]);"""),
(B, "Math Object", "round, floor, ceil, sqrt, pow, random.", CON, "", """console.log(Math.round(4.6));
console.log(Math.floor(4.9));
console.log(Math.ceil(4.1));
console.log(Math.sqrt(144));
console.log(Math.pow(2, 10));
console.log(Math.abs(-25));
console.log(Math.PI.toFixed(4));
console.log("Dice:", Math.floor(Math.random() * 6) + 1);"""),
(B, "Date Object", "Show today's date and time.", """<h2 id="d"></h2><p id="t"></p>""", "", """const now = new Date();
const days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
document.getElementById("d").textContent =
  days[now.getDay()] + ", " + now.getDate() + "/" + (now.getMonth() + 1) + "/" + now.getFullYear();
document.getElementById("t").textContent = "Time: " + now.toLocaleTimeString();
console.log("Year:", now.getFullYear());"""),
(B, "Factorial of a Number", "n! = 1 × 2 × 3 × … × n", CON, "", """function factorial(n) {
  let f = 1;
  for (let i = 2; i <= n; i++) f *= i;
  return f;
}
for (let n = 0; n <= 10; n++) console.log(n + "! =", factorial(n));"""),
(I, "Prime Number Check", "A prime number has only two factors.", CON, "", """function isPrime(n) {
  if (n < 2) return false;
  for (let i = 2; i * i <= n; i++) if (n % i === 0) return false;
  return true;
}
const primes = [];
for (let n = 1; n <= 50; n++) if (isPrime(n)) primes.push(n);
console.log("Primes up to 50:", primes.join(", "));
console.log("Is 97 prime?", isPrime(97));"""),
(I, "Fibonacci Series", "Each number is the sum of the two before it.", CON, "", """let a = 0, b = 1;
const series = [a, b];
for (let i = 2; i < 15; i++) {
  const c = a + b;
  series.push(c);
  a = b;
  b = c;
}
console.log(series.join(", "));"""),
(I, "Palindrome Check", "A word that reads the same backwards.", CON, "", """function isPalindrome(text) {
  const clean = text.toLowerCase().replace(/[^a-z0-9]/g, "");
  return clean === clean.split("").reverse().join("");
}
["madam", "racecar", "COPA", "Never odd or even", "12321"].forEach(w =>
  console.log(`"${w}" →`, isPalindrome(w) ? "Palindrome" : "Not palindrome"));"""),
(I, "Reverse a Number", "Reverse the digits using a loop.", CON, "", """function reverse(n) {
  let rev = 0;
  while (n > 0) {
    rev = rev * 10 + (n % 10);
    n = Math.floor(n / 10);
  }
  return rev;
}
console.log(reverse(12345));
console.log(reverse(9070));"""),
(I, "Largest of Three Numbers", "Using if-else and Math.max.", CON, "", """function largest(a, b, c) {
  if (a >= b && a >= c) return a;
  else if (b >= c) return b;
  else return c;
}
console.log(largest(12, 45, 33));
console.log(largest(99, 5, 70));
console.log("Using Math.max:", Math.max(12, 45, 33));"""),
(I, "Leap Year Check", "Divisible by 4, but century years must be divisible by 400.", CON, "", """function isLeap(y) {
  return (y % 4 === 0 && y % 100 !== 0) || y % 400 === 0;
}
[1900, 2000, 2024, 2026, 2028].forEach(y => console.log(y, isLeap(y) ? "Leap year" : "Not a leap year"));"""),
(I, "map, filter and reduce", "Powerful array methods.", CON, "", """const marks = [45, 78, 32, 90, 66, 28];
const bonus = marks.map(m => m + 5);
const passed = marks.filter(m => m >= 40);
const total = marks.reduce((sum, m) => sum + m, 0);
console.log("Marks  :", marks);
console.log("+5 each:", bonus);
console.log("Passed :", passed);
console.log("Total  :", total);"""),
(I, "Sorting Arrays", "Sort numbers and names, ascending and descending.", CON, "", """const nums = [40, 3, 100, 25, 8];
console.log([...nums].sort());                      // wrong for numbers!
console.log([...nums].sort((a, b) => a - b));       // ascending
console.log([...nums].sort((a, b) => b - a));       // descending
const names = ["Ravi", "amit", "Neha", "Kiran"];
console.log(names.sort((a, b) => a.localeCompare(b)));"""),
(I, "find, includes and indexOf", "Search inside arrays.", CON, "", """const fruits = ["apple", "banana", "mango", "grapes"];
console.log(fruits.includes("mango"));
console.log(fruits.indexOf("banana"));
console.log(fruits.indexOf("kiwi"));
const students = [{ n: "Amit", m: 70 }, { n: "Neha", m: 92 }, { n: "Ravi", m: 55 }];
console.log(students.find(s => s.m > 80));
console.log(students.findIndex(s => s.n === "Ravi"));"""),
(I, "Spread and Destructuring", "Copy, merge and unpack arrays and objects.", CON, "", """const a = [1, 2, 3], b = [4, 5];
const all = [...a, ...b];
console.log(all);
const [first, second, ...rest] = all;
console.log(first, second, rest);
const student = { name: "Neha", trade: "COPA", city: "Pune" };
const { name, trade } = student;
console.log(name, trade);
const copy = { ...student, city: "Mumbai" };
console.log(copy);"""),
(I, "Classes and Objects", "Create a blueprint (class) and objects from it.", CON, "", """class Student {
  constructor(name, marks) {
    this.name = name;
    this.marks = marks;
  }
  result() {
    return this.marks >= 40 ? "PASS" : "FAIL";
  }
  show() {
    console.log(`${this.name}: ${this.marks} → ${this.result()}`);
  }
}
new Student("Amit", 78).show();
new Student("Ravi", 35).show();"""),
(I, "Simple Interest Calculator", "Read inputs from a form and show the answer.", """<h2>Simple Interest</h2>
<label>Principal ₹ <input id="p" type="number" value="10000"></label><br><br>
<label>Rate % <input id="r" type="number" value="8"></label><br><br>
<label>Years <input id="t" type="number" value="3"></label><br><br>
<button id="calc">Calculate</button>
<h3 id="res"></h3>""", "input { width: 120px; padding: 6px; } button { padding: 8px 18px; }", """document.getElementById("calc").addEventListener("click", () => {
  const p = +document.getElementById("p").value;
  const r = +document.getElementById("r").value;
  const t = +document.getElementById("t").value;
  const si = (p * r * t) / 100;
  document.getElementById("res").textContent = `Interest = ₹${si}  |  Total = ₹${p + si}`;
});"""),
(I, "DOM Events – Change Text and Colour", "Change the page when a button is clicked.", """<h1 id="title">Hello COPA</h1>
<button id="b1">Change text</button>
<button id="b2">Change colour</button>
<button id="b3">Hide / Show</button>""", "button { margin: 4px; padding: 8px 14px; }", """const t = document.getElementById("title");
document.getElementById("b1").onclick = () => t.textContent = "Text changed by JavaScript!";
document.getElementById("b2").onclick = () => {
  const colors = ["red", "green", "blue", "orange", "purple"];
  t.style.color = colors[Math.floor(Math.random() * colors.length)];
};
document.getElementById("b3").onclick = () => t.style.display = t.style.display === "none" ? "block" : "none";"""),
(I, "Counter App", "Increase, decrease and reset a number.", """<div class="box"><h1 id="c">0</h1>
<button id="minus">−</button><button id="reset">Reset</button><button id="plus">+</button></div>""",
""".box { text-align: center; font-family: Arial; } h1 { font-size: 60px; margin: 10px; }
button { font-size: 20px; padding: 8px 18px; margin: 4px; border-radius: 8px; border: 0; background: #1554e0; color: #fff; }""",
"""let count = 0;
const show = () => {
  const el = document.getElementById("c");
  el.textContent = count;
  el.style.color = count > 0 ? "green" : count < 0 ? "red" : "black";
};
document.getElementById("plus").onclick = () => { count++; show(); };
document.getElementById("minus").onclick = () => { count--; show(); };
document.getElementById("reset").onclick = () => { count = 0; show(); };"""),
(I, "Form Validation", "Check the form with JavaScript before submitting.", """<form id="f">
  <input id="name" placeholder="Name"><br>
  <input id="mobile" placeholder="Mobile (10 digits)"><br>
  <input id="email" placeholder="Email"><br>
  <button>Register</button>
  <p id="msg"></p>
</form>""", "input { display: block; margin: 6px 0; padding: 8px; width: 240px; }", """document.getElementById("f").addEventListener("submit", e => {
  e.preventDefault();
  const name = document.getElementById("name").value.trim();
  const mobile = document.getElementById("mobile").value.trim();
  const email = document.getElementById("email").value.trim();
  const msg = document.getElementById("msg");
  let error = "";
  if (name.length < 3) error = "Name must have at least 3 letters.";
  else if (!/^[0-9]{10}$/.test(mobile)) error = "Mobile must be 10 digits.";
  else if (!/^\\S+@\\S+\\.\\S+$/.test(email)) error = "Enter a valid e-mail.";
  msg.style.color = error ? "red" : "green";
  msg.textContent = error || "Registration successful!";
});"""),
(I, "Digital Clock", "Update the time every second with setInterval.", """<div id="clock"></div>""",
"""#clock { font: bold 56px monospace; color: #18a957; background: #111; padding: 20px; text-align: center; border-radius: 12px; }""",
"""function tick() {
  const d = new Date();
  const pad = n => String(n).padStart(2, "0");
  document.getElementById("clock").textContent = pad(d.getHours()) + ":" + pad(d.getMinutes()) + ":" + pad(d.getSeconds());
}
tick();
setInterval(tick, 1000);"""),
(I, "Show / Hide Password", "Toggle the password field type.", """<input type="password" id="pw" value="copa@2026">
<label><input type="checkbox" id="show"> Show password</label>""", "#pw { padding: 8px; font-size: 16px; }", """document.getElementById("show").addEventListener("change", e => {
  document.getElementById("pw").type = e.target.checked ? "text" : "password";
});"""),
(A, "To-Do List App", "Add, complete and delete tasks.", """<h2>My Tasks</h2>
<input id="task" placeholder="New task"><button id="add">Add</button>
<ul id="list"></ul>""",
"""li { padding: 6px; cursor: pointer; } li.done { text-decoration: line-through; color: gray; }
li button { margin-left: 10px; color: red; border: 0; background: none; cursor: pointer; }
#task { padding: 6px; }""",
"""const list = document.getElementById("list");
function addTask(text) {
  if (!text.trim()) return;
  const li = document.createElement("li");
  li.textContent = text;
  const del = document.createElement("button");
  del.textContent = "✖";
  del.onclick = e => { e.stopPropagation(); li.remove(); };
  li.onclick = () => li.classList.toggle("done");
  li.appendChild(del);
  list.appendChild(li);
}
document.getElementById("add").onclick = () => {
  const box = document.getElementById("task");
  addTask(box.value);
  box.value = "";
};
["Learn HTML", "Practice CSS", "Finish JS project"].forEach(addTask);"""),
(A, "Calculator App", "A working calculator with buttons.", """<div class="calc">
  <input id="d" readonly>
  <div class="keys"></div>
</div>""",
""".calc { width: 230px; background: #222; padding: 12px; border-radius: 14px; }
#d { width: 100%; box-sizing: border-box; font-size: 26px; text-align: right; padding: 8px; margin-bottom: 8px; border: 0; border-radius: 6px; }
.keys { display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; }
.keys button { padding: 14px; font-size: 18px; border: 0; border-radius: 8px; cursor: pointer; }
.keys .op { background: #ff9f0a; color: #fff; }""",
"""const d = document.getElementById("d");
"789/456*123-0.=+C".split("").forEach(k => {
  const b = document.createElement("button");
  b.textContent = k;
  if ("/*-+=".includes(k)) b.className = "op";
  b.onclick = () => {
    if (k === "C") d.value = "";
    else if (k === "=") {
      try { d.value = Function("return " + d.value)(); } catch (e) { d.value = "Error"; }
    } else d.value += k;
  };
  document.querySelector(".keys").appendChild(b);
});"""),
(A, "Temperature Converter", "Live Celsius ↔ Fahrenheit conversion.", """<label>Celsius <input id="c" type="number" value="37"></label>
<label>Fahrenheit <input id="f" type="number"></label>""", "input { width: 100px; padding: 6px; margin: 6px; }", """const c = document.getElementById("c"), f = document.getElementById("f");
c.addEventListener("input", () => f.value = (c.value * 9 / 5 + 32).toFixed(1));
f.addEventListener("input", () => c.value = ((f.value - 32) * 5 / 9).toFixed(1));
c.dispatchEvent(new Event("input"));"""),
(A, "BMI Calculator", "Body Mass Index with a health message.", """<h2>BMI Calculator</h2>
Weight (kg): <input id="w" type="number" value="60"><br><br>
Height (cm): <input id="h" type="number" value="170"><br><br>
<button id="go">Calculate</button>
<h3 id="out"></h3>""", "input { width: 90px; padding: 6px; }", """document.getElementById("go").onclick = () => {
  const w = +document.getElementById("w").value;
  const h = +document.getElementById("h").value / 100;
  const bmi = w / (h * h);
  let msg = bmi < 18.5 ? "Underweight" : bmi < 25 ? "Normal" : bmi < 30 ? "Overweight" : "Obese";
  document.getElementById("out").textContent = `BMI = ${bmi.toFixed(1)} (${msg})`;
};
document.getElementById("go").click();"""),
(A, "Quiz App", "Multiple choice quiz with score.", """<div id="quiz"></div>""",
"""#quiz { font-family: Arial; max-width: 360px; } button { display: block; width: 100%; margin: 6px 0; padding: 10px; border: 1px solid #ccc; border-radius: 8px; background: #fff; cursor: pointer; text-align: left; }
button:hover { background: #e6eeff; }""",
"""const Q = [
  { q: "HTML stands for?", o: ["Hyper Text Markup Language", "High Tool Machine Language", "Home Text Make Language"], a: 0 },
  { q: "Which tag makes a link?", o: ["<img>", "<a>", "<p>"], a: 1 },
  { q: "Which language styles a web page?", o: ["Python", "CSS", "SQL"], a: 1 }
];
let i = 0, score = 0;
function show() {
  const box = document.getElementById("quiz");
  if (i === Q.length) { box.innerHTML = `<h2>Score: ${score} / ${Q.length}</h2>`; return; }
  box.innerHTML = `<h3>Q${i + 1}. ${Q[i].q.replace(/</g, "&lt;")}</h3>`;
  Q[i].o.forEach((opt, k) => {
    const b = document.createElement("button");
    b.textContent = opt;
    b.onclick = () => { if (k === Q[i].a) score++; i++; show(); };
    box.appendChild(b);
  });
}
show();"""),
(A, "Stopwatch", "Start, stop and reset with setInterval.", """<h1 id="t">00:00.0</h1>
<button id="s">Start</button><button id="p">Stop</button><button id="r">Reset</button>""", "h1 { font-family: monospace; font-size: 48px; } button { padding: 8px 16px; margin: 3px; }", """let ms = 0, timer = null;
const show = () => {
  const m = Math.floor(ms / 60000), s = Math.floor(ms / 1000) % 60, d = Math.floor(ms / 100) % 10;
  document.getElementById("t").textContent = String(m).padStart(2, "0") + ":" + String(s).padStart(2, "0") + "." + d;
};
document.getElementById("s").onclick = () => { if (!timer) timer = setInterval(() => { ms += 100; show(); }, 100); };
document.getElementById("p").onclick = () => { clearInterval(timer); timer = null; };
document.getElementById("r").onclick = () => { clearInterval(timer); timer = null; ms = 0; show(); };"""),
(A, "Notes App with localStorage", "Saved notes stay after reloading the page.", """<h2>My Notes</h2>
<textarea id="note" rows="5" cols="40" placeholder="Write something…"></textarea><br>
<button id="save">Save</button> <button id="clear">Clear</button> <span id="msg"></span>""", "", """const box = document.getElementById("note");
try { box.value = localStorage.getItem("myNote") || ""; } catch (e) {}
document.getElementById("save").onclick = () => {
  try { localStorage.setItem("myNote", box.value); } catch (e) {}
  document.getElementById("msg").textContent = "Saved ✔";
};
document.getElementById("clear").onclick = () => {
  box.value = "";
  try { localStorage.removeItem("myNote"); } catch (e) {}
  document.getElementById("msg").textContent = "Cleared";
};"""),
(A, "Live Search Filter", "Filter a list while typing.", """<input id="q" placeholder="Search trade…">
<ul id="list">
  <li>COPA</li><li>Electrician</li><li>Fitter</li><li>Welder</li><li>Plumber</li>
  <li>Mechanic Diesel</li><li>Electronics Mechanic</li><li>Draughtsman Civil</li>
</ul>""", "#q { padding: 8px; width: 220px; }", """document.getElementById("q").addEventListener("input", e => {
  const q = e.target.value.toLowerCase();
  document.querySelectorAll("#list li").forEach(li => {
    li.style.display = li.textContent.toLowerCase().includes(q) ? "" : "none";
  });
});"""),
(A, "Dynamic Marks Table", "Build a table from an array of objects.", """<h2>Result Sheet</h2><table id="t"></table>""",
"""table { border-collapse: collapse; } th, td { border: 1px solid #999; padding: 6px 12px; }
th { background: #1554e0; color: #fff; } .fail { color: red; font-weight: bold; }""",
"""const data = [
  { name: "Amit", theory: 72, practical: 88 },
  { name: "Neha", theory: 91, practical: 95 },
  { name: "Ravi", theory: 35, practical: 60 }
];
let html = "<tr><th>Name</th><th>Theory</th><th>Practical</th><th>Total</th><th>Result</th></tr>";
data.forEach(s => {
  const total = s.theory + s.practical;
  const pass = s.theory >= 40 && s.practical >= 40;
  html += `<tr><td>${s.name}</td><td>${s.theory}</td><td>${s.practical}</td><td>${total}</td><td class="${pass ? "" : "fail"}">${pass ? "PASS" : "FAIL"}</td></tr>`;
});
document.getElementById("t").innerHTML = html;"""),
(A, "JSON – stringify and parse", "Convert objects to text and back.", CON, "", """const student = { name: "Kiran", trade: "COPA", marks: [78, 85, 90] };
const text = JSON.stringify(student);
console.log("JSON text:", text);
console.log("Type:", typeof text);
const obj = JSON.parse(text);
console.log("Back to object:", obj.name, obj.marks[1]);
console.log(JSON.stringify(student, null, 2));"""),
(A, "Promises and async / await", "Wait for a slow task without freezing the page.", CON, "", """function download(file, seconds) {
  return new Promise(resolve => {
    setTimeout(() => resolve(file + " downloaded"), seconds * 1000);
  });
}
async function start() {
  console.log("Start…");
  const a = await download("notes.pdf", 1);
  console.log(a);
  const b = await download("video.mp4", 1);
  console.log(b);
  console.log("All done!");
}
start();
console.log("This line runs first (no waiting)");"""),
(A, "Image Slider", "Next / previous buttons and auto-play.", """<div class="slider">
  <img id="img" src="https://picsum.photos/id/1015/400/220" alt="slide">
  <button id="prev">❮</button><button id="next">❯</button>
  <p id="cap"></p>
</div>""",
""".slider { position: relative; width: 400px; max-width: 100%; }
.slider img { width: 100%; border-radius: 10px; display: block; }
.slider button { position: absolute; top: 40%; background: rgba(0,0,0,.5); color: #fff; border: 0; font-size: 22px; padding: 6px 12px; cursor: pointer; }
#prev { left: 6px; } #next { right: 6px; } #cap { text-align: center; }""",
"""const imgs = [1015, 1016, 1018, 1020];
let i = 0;
function show() {
  document.getElementById("img").src = `https://picsum.photos/id/${imgs[i]}/400/220`;
  document.getElementById("cap").textContent = `Slide ${i + 1} of ${imgs.length}`;
}
document.getElementById("next").onclick = () => { i = (i + 1) % imgs.length; show(); };
document.getElementById("prev").onclick = () => { i = (i - 1 + imgs.length) % imgs.length; show(); };
setInterval(() => document.getElementById("next").click(), 3000);
show();"""),
]

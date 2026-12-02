# HTML – 50 programs, basic → advanced.  (level, title, description, html, css, js)
B, I, A = 1, 2, 3
P = [
(B, "Basic HTML Page Structure", "The skeleton every web page starts with: doctype, html, head and body.", """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>My First Page</title>
</head>
<body>
  <h1>Hello, World!</h1>
  <p>This is my first web page.</p>
</body>
</html>""", "", ""),
(B, "Headings h1 to h6", "Six levels of headings – h1 is the biggest, h6 the smallest.", """<h1>Heading 1 – Main title</h1>
<h2>Heading 2 – Section</h2>
<h3>Heading 3 – Sub-section</h3>
<h4>Heading 4</h4>
<h5>Heading 5</h5>
<h6>Heading 6 – Smallest</h6>""", "", ""),
(B, "Paragraph and Line Break", "Paragraphs with <p>, a new line with <br>.", """<p>COPA stands for Computer Operator and Programming Assistant.</p>
<p>This is the first line.<br>This is the second line.<br>This is the third line.</p>
<p>Address:<br>ITI Pune,<br>Maharashtra – 411001</p>""", "", ""),
(B, "Text Formatting Tags", "Bold, italic, underline, highlight, small, deleted and inserted text.", """<p><b>Bold text</b> and <strong>strong (important) text</strong></p>
<p><i>Italic text</i> and <em>emphasised text</em></p>
<p><u>Underlined text</u></p>
<p><mark>Highlighted text</mark></p>
<p><small>Small text</small></p>
<p>Price: <del>₹999</del> <ins>₹699</ins></p>""", "", ""),
(B, "Superscript and Subscript", "Write formulas using <sup> and <sub>.", """<h3>Maths</h3>
<p>(a + b)<sup>2</sup> = a<sup>2</sup> + 2ab + b<sup>2</sup></p>
<p>Area of circle = &pi;r<sup>2</sup></p>
<h3>Chemistry</h3>
<p>Water: H<sub>2</sub>O</p>
<p>Carbon dioxide: CO<sub>2</sub></p>""", "", ""),
(B, "Ordered List Types", "Numbered lists with type 1, A, a, I and start value.", """<h3>type="1"</h3><ol type="1"><li>Keyboard</li><li>Mouse</li></ol>
<h3>type="A"</h3><ol type="A"><li>Monitor</li><li>Printer</li></ol>
<h3>type="i" start="3"</h3><ol type="i" start="3"><li>RAM</li><li>ROM</li></ol>""", "", ""),
(B, "Unordered List Types", "Bullet lists with disc, circle and square.", """<h3>Input devices</h3>
<ul style="list-style-type: disc"><li>Keyboard</li><li>Scanner</li></ul>
<h3>Output devices</h3>
<ul style="list-style-type: circle"><li>Monitor</li><li>Printer</li></ul>
<h3>Storage</h3>
<ul style="list-style-type: square"><li>Hard Disk</li><li>Pen Drive</li></ul>""", "", ""),
(B, "Nested List", "A list inside another list.", """<h3>COPA Syllabus</h3>
<ol>
  <li>Office Tools
    <ul><li>MS Word</li><li>MS Excel</li><li>PowerPoint</li></ul>
  </li>
  <li>Programming
    <ul><li>HTML</li><li>JavaScript</li><li>Python</li></ul>
  </li>
</ol>""", "", ""),
(B, "Description List", "Terms and their meanings with <dl>, <dt> and <dd>.", """<h3>Computer Terms</h3>
<dl>
  <dt>CPU</dt><dd>Central Processing Unit – the brain of the computer.</dd>
  <dt>RAM</dt><dd>Random Access Memory – temporary memory.</dd>
  <dt>URL</dt><dd>Uniform Resource Locator – address of a web page.</dd>
</dl>""", "", ""),
(B, "Hyperlinks", "Links to a website, a new tab, e-mail and phone.", """<p><a href="https://www.google.com">Open Google</a></p>
<p><a href="https://www.wikipedia.org" target="_blank">Wikipedia (new tab)</a></p>
<p><a href="mailto:info@example.com">Send e-mail</a></p>
<p><a href="tel:+919999999999">Call us</a></p>
<p><a href="#bottom">Go to bottom of page</a></p>
<p style="margin-top:400px" id="bottom">You reached the bottom!</p>""", "", ""),
(B, "Image Tag", "Show a picture with src, alt, width and height.", """<h3>Image with alt text</h3>
<img src="https://picsum.photos/300/180" alt="Random photo" width="300" height="180">
<p>If the picture does not load, the <b>alt</b> text is shown.</p>
<img src="missing.jpg" alt="This image is missing">""", "", ""),
(B, "Image as a Link", "Click the picture to open a page.", """<a href="https://www.india.gov.in" target="_blank">
  <img src="https://picsum.photos/200/120" alt="Click me" width="200">
</a>
<p>Click the image to open india.gov.in</p>""", "", ""),
(B, "Simple Table", "Rows <tr>, header cells <th> and data cells <td>.", """<table border="1" cellpadding="8">
  <tr><th>Roll</th><th>Name</th><th>Marks</th></tr>
  <tr><td>1</td><td>Amit</td><td>85</td></tr>
  <tr><td>2</td><td>Neha</td><td>92</td></tr>
  <tr><td>3</td><td>Rahul</td><td>78</td></tr>
</table>""", "", ""),
(B, "Table with colspan and rowspan", "Merge cells across columns and rows.", """<table border="1" cellpadding="8">
  <tr><th rowspan="2">Name</th><th colspan="2">Marks</th></tr>
  <tr><th>Theory</th><th>Practical</th></tr>
  <tr><td>Amit</td><td>70</td><td>90</td></tr>
  <tr><td colspan="3" align="center">Result: PASS</td></tr>
</table>""", "", ""),
(B, "Table with caption, thead, tbody, tfoot", "A complete table structure.", """<table border="1" cellpadding="8">
  <caption><b>Monthly Expenses</b></caption>
  <thead><tr><th>Item</th><th>Amount (₹)</th></tr></thead>
  <tbody>
    <tr><td>Rent</td><td>5000</td></tr>
    <tr><td>Food</td><td>3000</td></tr>
    <tr><td>Internet</td><td>500</td></tr>
  </tbody>
  <tfoot><tr><th>Total</th><th>8500</th></tr></tfoot>
</table>""", "", ""),
(B, "Horizontal Rule and Preformatted Text", "<hr> draws a line; <pre> keeps spaces and new lines.", """<h3>Normal text ignores extra spaces</h3>
<p>A     B     C</p>
<hr>
<h3>Preformatted text keeps them</h3>
<pre>
  *
 ***
*****
</pre>""", "", ""),
(B, "Special Characters (Entities)", "Show symbols like <, >, &, ©, ₹ in HTML.", """<p>Less than: &lt;  Greater than: &gt;</p>
<p>Ampersand: &amp;  Quote: &quot;</p>
<p>Copyright: &copy;  Registered: &reg;  Trade mark: &trade;</p>
<p>Rupee: &#8377;  Degree: 30&deg;C  Space:A&nbsp;&nbsp;&nbsp;B</p>""", "", ""),
(B, "Blockquote, q and cite", "Long and short quotations.", """<blockquote>
  Arise, awake and stop not till the goal is reached.
</blockquote>
<p>— <cite>Swami Vivekananda</cite></p>
<p>Gandhiji said, <q>Be the change you wish to see in the world.</q></p>""", "", ""),
(B, "Abbreviation and Address", "<abbr> shows the full form on mouse over.", """<p><abbr title="Industrial Training Institute">ITI</abbr> offers the
<abbr title="Computer Operator and Programming Assistant">COPA</abbr> trade.</p>
<address>
  Written by Sanjay Rathod<br>
  ITI Campus, Pune<br>
  Phone: 99999 99999
</address>""", "", ""),
(B, "Comments, div and span", "Group content with div (block) and span (inline).", """<!-- This is a comment. It is not shown on the page. -->
<div style="background:#e6eeff; padding:10px">
  <h3>This is a div (block)</h3>
  <p>The word <span style="color:red; font-weight:bold">COPA</span> is inside a span (inline).</p>
</div>""", "", ""),
(I, "Login Form", "Username, password and submit button.", """<h2>Login</h2>
<form>
  <label for="user">Username</label><br>
  <input type="text" id="user" placeholder="Enter username"><br><br>
  <label for="pass">Password</label><br>
  <input type="password" id="pass" placeholder="Enter password"><br><br>
  <input type="checkbox" id="rem"> <label for="rem">Remember me</label><br><br>
  <button type="submit">Login</button>
</form>""", "", ""),
(I, "Student Registration Form", "A complete form with many input types.", """<h2>Student Registration</h2>
<form>
  Full name: <input type="text" name="name"><br><br>
  Date of birth: <input type="date" name="dob"><br><br>
  Gender: <input type="radio" name="g" id="m"><label for="m">Male</label>
          <input type="radio" name="g" id="f"><label for="f">Female</label><br><br>
  Trade: <select name="trade"><option>COPA</option><option>Electrician</option><option>Fitter</option></select><br><br>
  Address:<br><textarea rows="3" cols="30"></textarea><br><br>
  <input type="submit" value="Register"> <input type="reset" value="Clear">
</form>""", "", ""),
(I, "Radio Buttons and Checkboxes", "Choose one (radio) or many (checkbox).", """<h3>Choose your batch (only one)</h3>
<input type="radio" name="batch" id="b1" checked><label for="b1">Morning</label>
<input type="radio" name="batch" id="b2"><label for="b2">Afternoon</label>
<h3>Known software (many)</h3>
<input type="checkbox" id="c1" checked><label for="c1">MS Word</label><br>
<input type="checkbox" id="c2"><label for="c2">MS Excel</label><br>
<input type="checkbox" id="c3"><label for="c3">Python</label>""", "", ""),
(I, "Select Dropdown with optgroup", "A dropdown list with groups.", """<label for="course">Choose a course:</label>
<select id="course">
  <optgroup label="Computer">
    <option>COPA</option>
    <option selected>Web Design</option>
  </optgroup>
  <optgroup label="Electrical">
    <option>Electrician</option>
    <option>Wireman</option>
  </optgroup>
</select>
<h3>Multiple select (Ctrl + click)</h3>
<select multiple size="4"><option>HTML</option><option>CSS</option><option>JS</option><option>Python</option></select>""", "", ""),
(I, "Textarea, fieldset and legend", "Group related fields in a box.", """<form>
  <fieldset>
    <legend>Personal details</legend>
    Name: <input type="text"><br><br>
    Mobile: <input type="tel">
  </fieldset>
  <br>
  <fieldset>
    <legend>Feedback</legend>
    <textarea rows="4" cols="40" placeholder="Write your feedback…"></textarea>
  </fieldset>
</form>""", "", ""),
(I, "HTML5 Input Types", "email, number, date, time, color, range, url and more.", """<form>
  Email: <input type="email"><br><br>
  Age: <input type="number" min="14" max="60"><br><br>
  Date: <input type="date"> Time: <input type="time"><br><br>
  Favourite colour: <input type="color" value="#1554e0"><br><br>
  Volume: <input type="range" min="0" max="100"><br><br>
  Website: <input type="url" placeholder="https://"><br><br>
  Search: <input type="search"><br><br>
  Photo: <input type="file">
</form>""", "", ""),
(I, "Form Validation Attributes", "required, minlength, pattern, min and max – checked by the browser.", """<form>
  Name (required): <input type="text" required><br><br>
  Mobile (10 digits): <input type="text" pattern="[0-9]{10}" title="Enter 10 digits"><br><br>
  Password (min 6): <input type="password" minlength="6" required><br><br>
  Marks (0–100): <input type="number" min="0" max="100"><br><br>
  <button>Submit</button>
</form>
<p>Click Submit with empty fields to see the messages.</p>""", "", ""),
(I, "Datalist (suggestions)", "Show suggestions while typing.", """<label for="city">City:</label>
<input list="cities" id="city" placeholder="Start typing…">
<datalist id="cities">
  <option value="Mumbai">
  <option value="Pune">
  <option value="Nagpur">
  <option value="Nashik">
  <option value="Aurangabad">
</datalist>""", "", ""),
(I, "iframe – Page inside a Page", "Show another HTML page inside the current page.", """<h3>An iframe with its own content</h3>
<iframe width="320" height="160" style="border:2px solid #1554e0"
  srcdoc="<h2 style='color:green'>I am inside an iframe!</h2><p>This is another page.</p>"></iframe>""", "", ""),
(I, "Audio and Video Tags", "Media players with controls.", """<h3>Video</h3>
<video width="320" height="180" controls poster="https://picsum.photos/320/180">
  <source src="movie.mp4" type="video/mp4">
  Your browser does not support video.
</video>
<h3>Audio</h3>
<audio controls>
  <source src="song.mp3" type="audio/mpeg">
  Your browser does not support audio.
</audio>""", "", ""),
(I, "Marquee (Moving Text)", "Scrolling text – old tag, still asked in the COPA exam.", """<marquee bgcolor="#ffeaa7">Admissions open for COPA 2026–27!</marquee>
<marquee direction="right" scrollamount="8">Moving right, faster</marquee>
<marquee behavior="alternate">Bouncing text</marquee>
<marquee direction="up" height="80">Moving up</marquee>""", "", ""),
(I, "Semantic Page Layout", "header, nav, main, section, article, aside and footer.", """<header><h1>My Blog</h1></header>
<nav><a href="#">Home</a> | <a href="#">Posts</a> | <a href="#">Contact</a></nav>
<main>
  <article>
    <h2>What is HTML?</h2>
    <p>HTML is the language used to make web pages.</p>
  </article>
  <aside><h3>Latest</h3><p>CSS basics</p></aside>
</main>
<footer><p>&copy; 2026 My Blog</p></footer>""",
"""header, footer { background: #0b1f4d; color: #fff; padding: 10px; }
nav { background: #e6eeff; padding: 8px; }
main { display: flex; gap: 16px; padding: 10px; }
article { flex: 3; } aside { flex: 1; background: #fff8e1; padding: 8px; }""", ""),
(I, "Page Menu with Bookmarks", "Jump to sections of the same page with #id links.", """<nav>
  <a href="#html">HTML</a> | <a href="#css">CSS</a> | <a href="#js">JavaScript</a>
</nav>
<section id="html" style="height:250px"><h2>HTML</h2><p>Structure</p></section>
<section id="css" style="height:250px"><h2>CSS</h2><p>Design</p></section>
<section id="js" style="height:250px"><h2>JavaScript</h2><p>Actions</p><a href="#">Back to top</a></section>""", "", ""),
(I, "details and summary (FAQ)", "Click a question to open the answer – no JavaScript needed.", """<h2>FAQ</h2>
<details>
  <summary>What is COPA?</summary>
  <p>Computer Operator and Programming Assistant – a one-year ITI trade.</p>
</details>
<details>
  <summary>What is the duration?</summary>
  <p>One year (1200 hours).</p>
</details>
<details open>
  <summary>Is it useful?</summary>
  <p>Yes! It teaches office tools, web design and programming.</p>
</details>""", "", ""),
(I, "progress and meter", "Show progress and measurements.", """<p>Download: <progress value="70" max="100"></progress> 70%</p>
<p>Course completed: <progress value="3" max="12"></progress> 3 of 12</p>
<p>Disk used: <meter value="0.8" min="0" max="1" low="0.3" high="0.7">80%</meter></p>
<p>Battery: <meter value="25" min="0" max="100" low="30" high="80" optimum="90"></meter></p>""", "", ""),
(I, "figure and figcaption", "A picture with a caption below it.", """<figure>
  <img src="https://picsum.photos/280/160" alt="Computer lab" width="280">
  <figcaption>Fig. 1 – Our computer lab</figcaption>
</figure>""",
"""figure { display: inline-block; border: 1px solid #ccc; padding: 8px; }
figcaption { text-align: center; color: #555; font-style: italic; }""", ""),
(I, "Class Time Table", "A school time table using a styled table.", """<table>
  <caption>COPA Time Table</caption>
  <tr><th>Day</th><th>9–11</th><th>11–1</th><th>2–4</th></tr>
  <tr><td>Mon</td><td>Theory</td><td>Practical</td><td>ES</td></tr>
  <tr><td>Tue</td><td>Practical</td><td>Practical</td><td>Library</td></tr>
  <tr><td>Wed</td><td>Theory</td><td>Workshop Calc.</td><td>Practical</td></tr>
</table>""",
"""table { border-collapse: collapse; }
th, td { border: 1px solid #999; padding: 8px 14px; text-align: center; }
th { background: #1554e0; color: #fff; }
caption { font-weight: bold; margin-bottom: 6px; }""", ""),
(I, "Bio-data / Resume Page", "A simple personal resume page.", """<h1>Rahul Patil</h1>
<p>📞 99999 99999 | ✉ rahul@example.com | Pune</p>
<h2>Objective</h2>
<p>To work as a Computer Operator and grow my skills.</p>
<h2>Education</h2>
<table border="1" cellpadding="6"><tr><th>Course</th><th>Year</th><th>%</th></tr>
<tr><td>SSC</td><td>2024</td><td>78</td></tr><tr><td>ITI COPA</td><td>2026</td><td>85</td></tr></table>
<h2>Skills</h2>
<ul><li>MS Office</li><li>HTML, CSS</li><li>Typing 35 WPM</li></ul>""",
"""body { font-family: Arial; max-width: 600px; }
h2 { color: #1554e0; border-bottom: 2px solid #1554e0; }""", ""),
(A, "SVG Drawing", "Draw shapes with Scalable Vector Graphics.", """<svg width="320" height="200">
  <rect x="10" y="10" width="120" height="70" fill="#1554e0" rx="10"/>
  <circle cx="220" cy="50" r="40" fill="#ffc21a"/>
  <line x1="10" y1="120" x2="300" y2="120" stroke="#e5383b" stroke-width="4"/>
  <polygon points="60,190 110,130 160,190" fill="#18a957"/>
  <text x="180" y="170" font-size="20" fill="#333">SVG</text>
</svg>""", "", ""),
(A, "Canvas Drawing", "Draw with JavaScript on a <canvas>.", """<canvas id="c" width="320" height="200" style="border:1px solid #ccc"></canvas>""", "",
"""const ctx = document.getElementById("c").getContext("2d");
ctx.fillStyle = "#1554e0";
ctx.fillRect(20, 20, 120, 80);
ctx.beginPath();
ctx.arc(230, 70, 50, 0, Math.PI * 2);
ctx.fillStyle = "#ffc21a";
ctx.fill();
ctx.font = "24px Arial";
ctx.fillStyle = "#333";
ctx.fillText("Canvas", 110, 170);"""),
(A, "Tooltips and data-* attributes", "title shows a tooltip; data-* stores extra information.", """<p>Move the mouse over: <span title="Computer Operator and Programming Assistant" style="border-bottom:1px dotted">COPA</span></p>
<ul id="list">
  <li data-price="45">Notebook</li>
  <li data-price="10">Pen</li>
</ul>
<p id="out"></p>""", "",
"""const items = document.querySelectorAll("#list li");
let text = "";
items.forEach(li => { text += li.textContent + " costs ₹" + li.dataset.price + ". "; });
document.getElementById("out").textContent = text;"""),
(A, "Accessible Form (labels and ARIA)", "A form that screen readers can understand.", """<form aria-labelledby="ftitle">
  <h2 id="ftitle">Contact us</h2>
  <label for="nm">Name</label>
  <input id="nm" type="text" required aria-required="true"><br><br>
  <label for="em">Email</label>
  <input id="em" type="email" aria-describedby="emhelp">
  <small id="emhelp">We never share your e-mail.</small><br><br>
  <button type="submit" aria-label="Send the contact form">Send</button>
</form>""", "", ""),
(A, "Responsive Image with picture", "The browser picks the best image for the screen size.", """<picture>
  <source media="(min-width: 700px)" srcset="https://picsum.photos/id/1/600/250">
  <source media="(min-width: 400px)" srcset="https://picsum.photos/id/2/400/200">
  <img src="https://picsum.photos/id/3/250/150" alt="Responsive picture" style="max-width:100%">
</picture>
<p>Resize the output panel – a different picture is shown.</p>""", "", ""),
(A, "Complete head with SEO meta tags", "Everything a professional page puts in <head>.", """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>COPA Courses | ITI Pune</title>
  <meta name="description" content="Learn COPA trade – MS Office, HTML, Python.">
  <meta name="keywords" content="COPA, ITI, HTML, Python">
  <meta name="author" content="ITI Pune">
  <meta property="og:title" content="COPA Courses">
  <link rel="icon" href="favicon.ico">
</head>
<body>
  <h1>Open the code to see the head section</h1>
</body>
</html>""", "", ""),
(A, "contenteditable Notes", "Make any element editable in the browser.", """<h3>Click the box and type</h3>
<div contenteditable="true" style="border:2px dashed #1554e0; padding:12px; min-height:80px">
  You can edit this text…
</div>
<p contenteditable="true"><b>This paragraph</b> is also editable.</p>""", "", ""),
(A, "dialog Element (Popup)", "A built-in popup box.", """<button id="open">Open dialog</button>
<dialog id="dlg">
  <h3>Hello!</h3>
  <p>This is an HTML dialog box.</p>
  <button id="close">Close</button>
</dialog>""", "",
"""const d = document.getElementById("dlg");
document.getElementById("open").onclick = () => d.showModal();
document.getElementById("close").onclick = () => d.close();"""),
(A, "template Element", "Hidden HTML that JavaScript copies again and again.", """<template id="card">
  <div style="border:1px solid #ccc; padding:8px; margin:6px; border-radius:8px">
    <b class="name"></b> – <span class="trade"></span>
  </div>
</template>
<div id="list"></div>""", "",
"""const data = [["Amit", "COPA"], ["Neha", "Electrician"], ["Ravi", "Fitter"]];
const tpl = document.getElementById("card");
data.forEach(([name, trade]) => {
  const c = tpl.content.cloneNode(true);
  c.querySelector(".name").textContent = name;
  c.querySelector(".trade").textContent = trade;
  document.getElementById("list").appendChild(c);
});"""),
(A, "Drag and Drop", "draggable elements dropped into a box.", """<p>Drag the items into the box:</p>
<span draggable="true" id="i1" class="item">HTML</span>
<span draggable="true" id="i2" class="item">CSS</span>
<span draggable="true" id="i3" class="item">JS</span>
<div id="box">Drop here</div>""",
""".item { display: inline-block; padding: 8px 14px; margin: 4px; background: #1554e0; color: #fff; border-radius: 6px; cursor: move; }
#box { margin-top: 14px; min-height: 80px; border: 3px dashed #999; padding: 10px; }""",
"""document.querySelectorAll(".item").forEach(el =>
  el.addEventListener("dragstart", e => e.dataTransfer.setData("text", el.id)));
const box = document.getElementById("box");
box.addEventListener("dragover", e => e.preventDefault());
box.addEventListener("drop", e => {
  e.preventDefault();
  box.appendChild(document.getElementById(e.dataTransfer.getData("text")));
});"""),
(A, "Product Landing Page", "A complete one-page product site.", """<header><h1>SmartPen</h1><nav><a href="#f">Features</a> <a href="#p">Price</a></nav></header>
<section class="hero"><h2>Write smarter, not harder</h2><p>The pen that saves your notes to the phone.</p><a class="btn" href="#p">Buy now</a></section>
<section id="f" class="grid">
  <div><h3>✍ Smooth</h3><p>Writes on any paper.</p></div>
  <div><h3>☁ Cloud</h3><p>Notes saved online.</p></div>
  <div><h3>🔋 10 days</h3><p>Long battery life.</p></div>
</section>
<section id="p" class="price"><h2>₹ 1,499 only</h2></section>
<footer>&copy; 2026 SmartPen</footer>""",
"""body { margin: 0; font-family: Arial; }
header { display: flex; justify-content: space-between; align-items: center; padding: 10px 20px; background: #0b1f4d; color: #fff; }
header a { color: #fff; margin-left: 12px; }
.hero { text-align: center; padding: 40px 20px; background: linear-gradient(135deg, #1554e0, #7b3fe4); color: #fff; }
.btn { background: #ffc21a; color: #000; padding: 10px 20px; border-radius: 30px; text-decoration: none; }
.grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; padding: 20px; }
.grid div { background: #f3f6fc; padding: 12px; border-radius: 10px; text-align: center; }
.price { text-align: center; color: #18a957; }
footer { text-align: center; padding: 10px; background: #eee; }""", ""),
(A, "College Website Home Page", "A complete multi-section home page – the final HTML project.", """<header class="top">
  <h1>Govt. ITI Pune</h1>
  <nav><a href="#">Home</a><a href="#courses">Courses</a><a href="#notice">Notices</a><a href="#contact">Contact</a></nav>
</header>
<marquee>Admissions open for 2026–27 – apply online!</marquee>
<main>
  <section id="courses">
    <h2>Our Courses</h2>
    <table><tr><th>Trade</th><th>Duration</th><th>Seats</th></tr>
      <tr><td>COPA</td><td>1 Year</td><td>48</td></tr>
      <tr><td>Electrician</td><td>2 Years</td><td>40</td></tr></table>
  </section>
  <aside id="notice"><h2>Notices</h2><ul><li>Exam from 10 Dec</li><li>Holiday on 25 Dec</li></ul></aside>
</main>
<section id="contact"><h2>Contact</h2>
  <form><input placeholder="Name"> <input type="email" placeholder="Email"> <button>Send</button></form>
</section>
<footer>&copy; 2026 Govt. ITI Pune</footer>""",
"""body { margin: 0; font-family: Arial; background: #f3f6fc; }
.top { background: #0b1f4d; color: #fff; padding: 12px 20px; }
.top nav a { color: #ffc21a; margin-right: 14px; text-decoration: none; }
main { display: flex; gap: 16px; padding: 16px; flex-wrap: wrap; }
#courses { flex: 2; } #notice { flex: 1; background: #fff8e1; padding: 10px; border-radius: 8px; }
table { border-collapse: collapse; width: 100%; background: #fff; }
th, td { border: 1px solid #ccc; padding: 8px; } th { background: #1554e0; color: #fff; }
#contact { padding: 0 16px 16px; }
footer { text-align: center; background: #0b1f4d; color: #fff; padding: 10px; }""", ""),
]

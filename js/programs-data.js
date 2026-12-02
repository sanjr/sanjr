/* COPA MCQ – Practical Programs Library: 50 HTML, 50 CSS, 50 JavaScript and 50 Python programs (basic → advanced).
   lv: 1 = Basic, 2 = Intermediate, 3 = Advanced.  Python "out" is the real output of the program with input "in".
   Built by tools/programs/build.py – edit the files in tools/programs/, then run it again. */
window.COPA_PROGRAMS = [
{
"id": "h1",
"l": "html",
"lv": 1,
"t": "Basic HTML Page Structure",
"d": "The skeleton every web page starts with: doctype, html, head and body.",
"html": "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n  <meta charset=\"UTF-8\">\n  <title>My First Page</title>\n</head>\n<body>\n  <h1>Hello, World!</h1>\n  <p>This is my first web page.</p>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h2",
"l": "html",
"lv": 1,
"t": "Headings h1 to h6",
"d": "Six levels of headings – h1 is the biggest, h6 the smallest.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Headings h1 to h6</title>\n</head>\n<body>\n<h1>Heading 1 – Main title</h1>\n<h2>Heading 2 – Section</h2>\n<h3>Heading 3 – Sub-section</h3>\n<h4>Heading 4</h4>\n<h5>Heading 5</h5>\n<h6>Heading 6 – Smallest</h6>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h3",
"l": "html",
"lv": 1,
"t": "Paragraph and Line Break",
"d": "Paragraphs with <p>, a new line with <br>.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Paragraph and Line Break</title>\n</head>\n<body>\n<p>COPA stands for Computer Operator and Programming Assistant.</p>\n<p>This is the first line.<br>This is the second line.<br>This is the third line.</p>\n<p>Address:<br>ITI Pune,<br>Maharashtra – 411001</p>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h4",
"l": "html",
"lv": 1,
"t": "Text Formatting Tags",
"d": "Bold, italic, underline, highlight, small, deleted and inserted text.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Text Formatting Tags</title>\n</head>\n<body>\n<p><b>Bold text</b> and <strong>strong (important) text</strong></p>\n<p><i>Italic text</i> and <em>emphasised text</em></p>\n<p><u>Underlined text</u></p>\n<p><mark>Highlighted text</mark></p>\n<p><small>Small text</small></p>\n<p>Price: <del>₹999</del> <ins>₹699</ins></p>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h5",
"l": "html",
"lv": 1,
"t": "Superscript and Subscript",
"d": "Write formulas using <sup> and <sub>.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Superscript and Subscript</title>\n</head>\n<body>\n<h3>Maths</h3>\n<p>(a + b)<sup>2</sup> = a<sup>2</sup> + 2ab + b<sup>2</sup></p>\n<p>Area of circle = &pi;r<sup>2</sup></p>\n<h3>Chemistry</h3>\n<p>Water: H<sub>2</sub>O</p>\n<p>Carbon dioxide: CO<sub>2</sub></p>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h6",
"l": "html",
"lv": 1,
"t": "Ordered List Types",
"d": "Numbered lists with type 1, A, a, I and start value.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Ordered List Types</title>\n</head>\n<body>\n<h3>type=\"1\"</h3>\n<ol type=\"1\"><li>Keyboard</li><li>Mouse</li></ol>\n<h3>type=\"A\"</h3>\n<ol type=\"A\"><li>Monitor</li><li>Printer</li></ol>\n<h3>type=\"i\" start=\"3\"</h3>\n<ol type=\"i\" start=\"3\"><li>RAM</li><li>ROM</li></ol>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h7",
"l": "html",
"lv": 1,
"t": "Unordered List Types",
"d": "Bullet lists with disc, circle and square.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Unordered List Types</title>\n</head>\n<body>\n<h3>Input devices</h3>\n<ul style=\"list-style-type: disc\"><li>Keyboard</li><li>Scanner</li></ul>\n<h3>Output devices</h3>\n<ul style=\"list-style-type: circle\"><li>Monitor</li><li>Printer</li></ul>\n<h3>Storage</h3>\n<ul style=\"list-style-type: square\"><li>Hard Disk</li><li>Pen Drive</li></ul>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h8",
"l": "html",
"lv": 1,
"t": "Nested List",
"d": "A list inside another list.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Nested List</title>\n</head>\n<body>\n<h3>COPA Syllabus</h3>\n<ol>\n  <li>Office Tools\n    <ul><li>MS Word</li><li>MS Excel</li><li>PowerPoint</li></ul>\n  </li>\n  <li>Programming\n    <ul><li>HTML</li><li>JavaScript</li><li>Python</li></ul>\n  </li>\n</ol>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h9",
"l": "html",
"lv": 1,
"t": "Description List",
"d": "Terms and their meanings with <dl>, <dt> and <dd>.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Description List</title>\n</head>\n<body>\n<h3>Computer Terms</h3>\n<dl>\n  <dt>CPU</dt><dd>Central Processing Unit – the brain of the computer.</dd>\n  <dt>RAM</dt><dd>Random Access Memory – temporary memory.</dd>\n  <dt>URL</dt><dd>Uniform Resource Locator – address of a web page.</dd>\n</dl>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h10",
"l": "html",
"lv": 1,
"t": "Hyperlinks",
"d": "Links to a website, a new tab, e-mail and phone.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Hyperlinks</title>\n</head>\n<body>\n<p><a href=\"https://www.google.com\">Open Google</a></p>\n<p><a href=\"https://www.wikipedia.org\" target=\"_blank\">Wikipedia (new tab)</a></p>\n<p><a href=\"mailto:info@example.com\">Send e-mail</a></p>\n<p><a href=\"tel:+919999999999\">Call us</a></p>\n<p><a href=\"#bottom\">Go to bottom of page</a></p>\n<p style=\"margin-top:400px\" id=\"bottom\">You reached the bottom!</p>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h11",
"l": "html",
"lv": 1,
"t": "Image Tag",
"d": "Show a picture with src, alt, width and height.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Image Tag</title>\n</head>\n<body>\n<h3>Image with alt text</h3>\n<img src=\"https://picsum.photos/300/180\" alt=\"Random photo\" width=\"300\" height=\"180\">\n<p>If the picture does not load, the <b>alt</b> text is shown.</p>\n<img src=\"missing.jpg\" alt=\"This image is missing\">\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h12",
"l": "html",
"lv": 1,
"t": "Image as a Link",
"d": "Click the picture to open a page.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Image as a Link</title>\n</head>\n<body>\n<a href=\"https://www.india.gov.in\" target=\"_blank\">\n  <img src=\"https://picsum.photos/200/120\" alt=\"Click me\" width=\"200\">\n</a>\n<p>Click the image to open india.gov.in</p>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h13",
"l": "html",
"lv": 1,
"t": "Simple Table",
"d": "Rows <tr>, header cells <th> and data cells <td>.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Simple Table</title>\n</head>\n<body>\n<table border=\"1\" cellpadding=\"8\">\n  <tr><th>Roll</th><th>Name</th><th>Marks</th></tr>\n  <tr><td>1</td><td>Amit</td><td>85</td></tr>\n  <tr><td>2</td><td>Neha</td><td>92</td></tr>\n  <tr><td>3</td><td>Rahul</td><td>78</td></tr>\n</table>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h14",
"l": "html",
"lv": 1,
"t": "Table with colspan and rowspan",
"d": "Merge cells across columns and rows.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Table with colspan and rowspan</title>\n</head>\n<body>\n<table border=\"1\" cellpadding=\"8\">\n  <tr><th rowspan=\"2\">Name</th><th colspan=\"2\">Marks</th></tr>\n  <tr><th>Theory</th><th>Practical</th></tr>\n  <tr><td>Amit</td><td>70</td><td>90</td></tr>\n  <tr><td colspan=\"3\" align=\"center\">Result: PASS</td></tr>\n</table>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h15",
"l": "html",
"lv": 1,
"t": "Table with caption, thead, tbody, tfoot",
"d": "A complete table structure.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Table with caption, thead, tbody, tfoot</title>\n</head>\n<body>\n<table border=\"1\" cellpadding=\"8\">\n  <caption><b>Monthly Expenses</b></caption>\n  <thead><tr><th>Item</th><th>Amount (₹)</th></tr></thead>\n  <tbody>\n    <tr><td>Rent</td><td>5000</td></tr>\n    <tr><td>Food</td><td>3000</td></tr>\n    <tr><td>Internet</td><td>500</td></tr>\n  </tbody>\n  <tfoot><tr><th>Total</th><th>8500</th></tr></tfoot>\n</table>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h16",
"l": "html",
"lv": 1,
"t": "Horizontal Rule and Preformatted Text",
"d": "<hr> draws a line; <pre> keeps spaces and new lines.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Horizontal Rule and Preformatted Text</title>\n</head>\n<body>\n<h3>Normal text ignores extra spaces</h3>\n<p>A     B     C</p>\n<hr>\n<h3>Preformatted text keeps them</h3>\n<pre>\n  *\n ***\n*****\n</pre>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h17",
"l": "html",
"lv": 1,
"t": "Special Characters (Entities)",
"d": "Show symbols like <, >, &, ©, ₹ in HTML.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Special Characters (Entities)</title>\n</head>\n<body>\n<p>Less than: &lt;  Greater than: &gt;</p>\n<p>Ampersand: &amp;  Quote: &quot;</p>\n<p>Copyright: &copy;  Registered: &reg;  Trade mark: &trade;</p>\n<p>Rupee: &#8377;  Degree: 30&deg;C  Space:A&nbsp;&nbsp;&nbsp;B</p>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h18",
"l": "html",
"lv": 1,
"t": "Blockquote, q and cite",
"d": "Long and short quotations.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Blockquote, q and cite</title>\n</head>\n<body>\n<blockquote>\n  Arise, awake and stop not till the goal is reached.\n</blockquote>\n<p>— <cite>Swami Vivekananda</cite></p>\n<p>Gandhiji said, <q>Be the change you wish to see in the world.</q></p>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h19",
"l": "html",
"lv": 1,
"t": "Abbreviation and Address",
"d": "<abbr> shows the full form on mouse over.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Abbreviation and Address</title>\n</head>\n<body>\n<p><abbr title=\"Industrial Training Institute\">ITI</abbr> offers the\n<abbr title=\"Computer Operator and Programming Assistant\">COPA</abbr> trade.</p>\n<address>\n  Written by Sanjay Rathod<br>\n  ITI Campus, Pune<br>\n  Phone: 99999 99999\n</address>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h20",
"l": "html",
"lv": 1,
"t": "Comments, div and span",
"d": "Group content with div (block) and span (inline).",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Comments, div and span</title>\n</head>\n<body>\n<!-- This is a comment. It is not shown on the page. -->\n<div style=\"background:#e6eeff; padding:10px\">\n  <h3>This is a div (block)</h3>\n  <p>The word <span style=\"color:red; font-weight:bold\">COPA</span> is inside a span (inline).</p>\n</div>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h21",
"l": "html",
"lv": 2,
"t": "Login Form",
"d": "Username, password and submit button.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Login Form</title>\n</head>\n<body>\n<h2>Login</h2>\n<form>\n  <label for=\"user\">Username</label><br>\n  <input type=\"text\" id=\"user\" placeholder=\"Enter username\"><br><br>\n  <label for=\"pass\">Password</label><br>\n  <input type=\"password\" id=\"pass\" placeholder=\"Enter password\"><br><br>\n  <input type=\"checkbox\" id=\"rem\"> <label for=\"rem\">Remember me</label><br><br>\n  <button type=\"submit\">Login</button>\n</form>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h22",
"l": "html",
"lv": 2,
"t": "Student Registration Form",
"d": "A complete form with many input types.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Student Registration Form</title>\n</head>\n<body>\n<h2>Student Registration</h2>\n<form>\n  Full name: <input type=\"text\" name=\"name\"><br><br>\n  Date of birth: <input type=\"date\" name=\"dob\"><br><br>\n  Gender: <input type=\"radio\" name=\"g\" id=\"m\"><label for=\"m\">Male</label>\n          <input type=\"radio\" name=\"g\" id=\"f\"><label for=\"f\">Female</label><br><br>\n  Trade: <select name=\"trade\"><option>COPA</option><option>Electrician</option><option>Fitter</option></select><br><br>\n  Address:<br><textarea rows=\"3\" cols=\"30\"></textarea><br><br>\n  <input type=\"submit\" value=\"Register\"> <input type=\"reset\" value=\"Clear\">\n</form>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h23",
"l": "html",
"lv": 2,
"t": "Radio Buttons and Checkboxes",
"d": "Choose one (radio) or many (checkbox).",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Radio Buttons and Checkboxes</title>\n</head>\n<body>\n<h3>Choose your batch (only one)</h3>\n<input type=\"radio\" name=\"batch\" id=\"b1\" checked><label for=\"b1\">Morning</label>\n<input type=\"radio\" name=\"batch\" id=\"b2\"><label for=\"b2\">Afternoon</label>\n<h3>Known software (many)</h3>\n<input type=\"checkbox\" id=\"c1\" checked><label for=\"c1\">MS Word</label><br>\n<input type=\"checkbox\" id=\"c2\"><label for=\"c2\">MS Excel</label><br>\n<input type=\"checkbox\" id=\"c3\"><label for=\"c3\">Python</label>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h24",
"l": "html",
"lv": 2,
"t": "Select Dropdown with optgroup",
"d": "A dropdown list with groups.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Select Dropdown with optgroup</title>\n</head>\n<body>\n<label for=\"course\">Choose a course:</label>\n<select id=\"course\">\n  <optgroup label=\"Computer\">\n    <option>COPA</option>\n    <option selected>Web Design</option>\n  </optgroup>\n  <optgroup label=\"Electrical\">\n    <option>Electrician</option>\n    <option>Wireman</option>\n  </optgroup>\n</select>\n<h3>Multiple select (Ctrl + click)</h3>\n<select multiple size=\"4\"><option>HTML</option><option>CSS</option><option>JS</option><option>Python</option></select>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h25",
"l": "html",
"lv": 2,
"t": "Textarea, fieldset and legend",
"d": "Group related fields in a box.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Textarea, fieldset and legend</title>\n</head>\n<body>\n<form>\n  <fieldset>\n    <legend>Personal details</legend>\n    Name: <input type=\"text\"><br><br>\n    Mobile: <input type=\"tel\">\n  </fieldset>\n  <br>\n  <fieldset>\n    <legend>Feedback</legend>\n    <textarea rows=\"4\" cols=\"40\" placeholder=\"Write your feedback…\"></textarea>\n  </fieldset>\n</form>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h26",
"l": "html",
"lv": 2,
"t": "HTML5 Input Types",
"d": "email, number, date, time, color, range, url and more.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>HTML5 Input Types</title>\n</head>\n<body>\n<form>\n  Email: <input type=\"email\"><br><br>\n  Age: <input type=\"number\" min=\"14\" max=\"60\"><br><br>\n  Date: <input type=\"date\"> Time: <input type=\"time\"><br><br>\n  Favourite colour: <input type=\"color\" value=\"#1554e0\"><br><br>\n  Volume: <input type=\"range\" min=\"0\" max=\"100\"><br><br>\n  Website: <input type=\"url\" placeholder=\"https://\"><br><br>\n  Search: <input type=\"search\"><br><br>\n  Photo: <input type=\"file\">\n</form>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h27",
"l": "html",
"lv": 2,
"t": "Form Validation Attributes",
"d": "required, minlength, pattern, min and max – checked by the browser.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Form Validation Attributes</title>\n</head>\n<body>\n<form>\n  Name (required): <input type=\"text\" required><br><br>\n  Mobile (10 digits): <input type=\"text\" pattern=\"[0-9]{10}\" title=\"Enter 10 digits\"><br><br>\n  Password (min 6): <input type=\"password\" minlength=\"6\" required><br><br>\n  Marks (0–100): <input type=\"number\" min=\"0\" max=\"100\"><br><br>\n  <button>Submit</button>\n</form>\n<p>Click Submit with empty fields to see the messages.</p>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h28",
"l": "html",
"lv": 2,
"t": "Datalist (suggestions)",
"d": "Show suggestions while typing.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Datalist (suggestions)</title>\n</head>\n<body>\n<label for=\"city\">City:</label>\n<input list=\"cities\" id=\"city\" placeholder=\"Start typing…\">\n<datalist id=\"cities\">\n  <option value=\"Mumbai\">\n  <option value=\"Pune\">\n  <option value=\"Nagpur\">\n  <option value=\"Nashik\">\n  <option value=\"Aurangabad\">\n</datalist>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h29",
"l": "html",
"lv": 2,
"t": "iframe – Page inside a Page",
"d": "Show another HTML page inside the current page.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>iframe – Page inside a Page</title>\n</head>\n<body>\n<h3>An iframe with its own content</h3>\n<iframe width=\"320\" height=\"160\" style=\"border:2px solid #1554e0\"\n  srcdoc=\"<h2 style='color:green'>I am inside an iframe!</h2>\n<p>This is another page.</p>\"></iframe>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h30",
"l": "html",
"lv": 2,
"t": "Audio and Video Tags",
"d": "Media players with controls.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Audio and Video Tags</title>\n</head>\n<body>\n<h3>Video</h3>\n<video width=\"320\" height=\"180\" controls poster=\"https://picsum.photos/320/180\">\n  <source src=\"movie.mp4\" type=\"video/mp4\">\n  Your browser does not support video.\n</video>\n<h3>Audio</h3>\n<audio controls>\n  <source src=\"song.mp3\" type=\"audio/mpeg\">\n  Your browser does not support audio.\n</audio>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h31",
"l": "html",
"lv": 2,
"t": "Marquee (Moving Text)",
"d": "Scrolling text – old tag, still asked in the COPA exam.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Marquee (Moving Text)</title>\n</head>\n<body>\n<marquee bgcolor=\"#ffeaa7\">Admissions open for COPA 2026–27!</marquee>\n<marquee direction=\"right\" scrollamount=\"8\">Moving right, faster</marquee>\n<marquee behavior=\"alternate\">Bouncing text</marquee>\n<marquee direction=\"up\" height=\"80\">Moving up</marquee>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h32",
"l": "html",
"lv": 2,
"t": "Semantic Page Layout",
"d": "header, nav, main, section, article, aside and footer.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Semantic Page Layout</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<header><h1>My Blog</h1>\n</header>\n<nav><a href=\"#\">Home</a> | <a href=\"#\">Posts</a> | <a href=\"#\">Contact</a></nav>\n<main>\n  <article>\n    <h2>What is HTML?</h2>\n    <p>HTML is the language used to make web pages.</p>\n  </article>\n  <aside><h3>Latest</h3>\n<p>CSS basics</p>\n</aside>\n</main>\n<footer><p>&copy; 2026 My Blog</p>\n</footer>\n</body>\n</html>",
"css": "header, footer { background: #0b1f4d; color: #fff; padding: 10px; }\nnav { background: #e6eeff; padding: 8px; }\nmain { display: flex; gap: 16px; padding: 10px; }\narticle { flex: 3; } aside { flex: 1; background: #fff8e1; padding: 8px; }",
"js": ""
},
{
"id": "h33",
"l": "html",
"lv": 2,
"t": "Page Menu with Bookmarks",
"d": "Jump to sections of the same page with #id links.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Page Menu with Bookmarks</title>\n</head>\n<body>\n<nav>\n  <a href=\"#html\">HTML</a> | <a href=\"#css\">CSS</a> | <a href=\"#js\">JavaScript</a>\n</nav>\n<section id=\"html\" style=\"height:250px\"><h2>HTML</h2>\n<p>Structure</p>\n</section>\n<section id=\"css\" style=\"height:250px\"><h2>CSS</h2>\n<p>Design</p>\n</section>\n<section id=\"js\" style=\"height:250px\"><h2>JavaScript</h2>\n<p>Actions</p>\n<a href=\"#\">Back to top</a></section>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h34",
"l": "html",
"lv": 2,
"t": "details and summary (FAQ)",
"d": "Click a question to open the answer – no JavaScript needed.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>details and summary (FAQ)</title>\n</head>\n<body>\n<h2>FAQ</h2>\n<details>\n  <summary>What is COPA?</summary>\n  <p>Computer Operator and Programming Assistant – a one-year ITI trade.</p>\n</details>\n<details>\n  <summary>What is the duration?</summary>\n  <p>One year (1200 hours).</p>\n</details>\n<details open>\n  <summary>Is it useful?</summary>\n  <p>Yes! It teaches office tools, web design and programming.</p>\n</details>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h35",
"l": "html",
"lv": 2,
"t": "progress and meter",
"d": "Show progress and measurements.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>progress and meter</title>\n</head>\n<body>\n<p>Download: <progress value=\"70\" max=\"100\"></progress> 70%</p>\n<p>Course completed: <progress value=\"3\" max=\"12\"></progress> 3 of 12</p>\n<p>Disk used: <meter value=\"0.8\" min=\"0\" max=\"1\" low=\"0.3\" high=\"0.7\">80%</meter></p>\n<p>Battery: <meter value=\"25\" min=\"0\" max=\"100\" low=\"30\" high=\"80\" optimum=\"90\"></meter></p>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h36",
"l": "html",
"lv": 2,
"t": "figure and figcaption",
"d": "A picture with a caption below it.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>figure and figcaption</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<figure>\n  <img src=\"https://picsum.photos/280/160\" alt=\"Computer lab\" width=\"280\">\n  <figcaption>Fig. 1 – Our computer lab</figcaption>\n</figure>\n</body>\n</html>",
"css": "figure { display: inline-block; border: 1px solid #ccc; padding: 8px; }\nfigcaption { text-align: center; color: #555; font-style: italic; }",
"js": ""
},
{
"id": "h37",
"l": "html",
"lv": 2,
"t": "Class Time Table",
"d": "A school time table using a styled table.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Class Time Table</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<table>\n  <caption>COPA Time Table</caption>\n  <tr><th>Day</th><th>9–11</th><th>11–1</th><th>2–4</th></tr>\n  <tr><td>Mon</td><td>Theory</td><td>Practical</td><td>ES</td></tr>\n  <tr><td>Tue</td><td>Practical</td><td>Practical</td><td>Library</td></tr>\n  <tr><td>Wed</td><td>Theory</td><td>Workshop Calc.</td><td>Practical</td></tr>\n</table>\n</body>\n</html>",
"css": "table { border-collapse: collapse; }\nth, td { border: 1px solid #999; padding: 8px 14px; text-align: center; }\nth { background: #1554e0; color: #fff; }\ncaption { font-weight: bold; margin-bottom: 6px; }",
"js": ""
},
{
"id": "h38",
"l": "html",
"lv": 2,
"t": "Bio-data / Resume Page",
"d": "A simple personal resume page.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Bio-data / Resume Page</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<h1>Rahul Patil</h1>\n<p>📞 99999 99999 | ✉ rahul@example.com | Pune</p>\n<h2>Objective</h2>\n<p>To work as a Computer Operator and grow my skills.</p>\n<h2>Education</h2>\n<table border=\"1\" cellpadding=\"6\"><tr><th>Course</th><th>Year</th><th>%</th></tr>\n<tr><td>SSC</td><td>2024</td><td>78</td></tr><tr><td>ITI COPA</td><td>2026</td><td>85</td></tr></table>\n<h2>Skills</h2>\n<ul><li>MS Office</li><li>HTML, CSS</li><li>Typing 35 WPM</li></ul>\n</body>\n</html>",
"css": "body { font-family: Arial; max-width: 600px; }\nh2 { color: #1554e0; border-bottom: 2px solid #1554e0; }",
"js": ""
},
{
"id": "h39",
"l": "html",
"lv": 3,
"t": "SVG Drawing",
"d": "Draw shapes with Scalable Vector Graphics.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>SVG Drawing</title>\n</head>\n<body>\n<svg width=\"320\" height=\"200\">\n  <rect x=\"10\" y=\"10\" width=\"120\" height=\"70\" fill=\"#1554e0\" rx=\"10\"/>\n  <circle cx=\"220\" cy=\"50\" r=\"40\" fill=\"#ffc21a\"/>\n  <line x1=\"10\" y1=\"120\" x2=\"300\" y2=\"120\" stroke=\"#e5383b\" stroke-width=\"4\"/>\n  <polygon points=\"60,190 110,130 160,190\" fill=\"#18a957\"/>\n  <text x=\"180\" y=\"170\" font-size=\"20\" fill=\"#333\">SVG</text>\n</svg>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h40",
"l": "html",
"lv": 3,
"t": "Canvas Drawing",
"d": "Draw with JavaScript on a <canvas>.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Canvas Drawing</title>\n</head>\n<body>\n<canvas id=\"c\" width=\"320\" height=\"200\" style=\"border:1px solid #ccc\"></canvas>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "const ctx = document.getElementById(\"c\").getContext(\"2d\");\nctx.fillStyle = \"#1554e0\";\nctx.fillRect(20, 20, 120, 80);\nctx.beginPath();\nctx.arc(230, 70, 50, 0, Math.PI * 2);\nctx.fillStyle = \"#ffc21a\";\nctx.fill();\nctx.font = \"24px Arial\";\nctx.fillStyle = \"#333\";\nctx.fillText(\"Canvas\", 110, 170);"
},
{
"id": "h41",
"l": "html",
"lv": 3,
"t": "Tooltips and data-* attributes",
"d": "title shows a tooltip; data-* stores extra information.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Tooltips and data-* attributes</title>\n</head>\n<body>\n<p>Move the mouse over: <span title=\"Computer Operator and Programming Assistant\" style=\"border-bottom:1px dotted\">COPA</span></p>\n<ul id=\"list\">\n  <li data-price=\"45\">Notebook</li>\n  <li data-price=\"10\">Pen</li>\n</ul>\n<p id=\"out\"></p>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "const items = document.querySelectorAll(\"#list li\");\nlet text = \"\";\nitems.forEach(li => { text += li.textContent + \" costs ₹\" + li.dataset.price + \". \"; });\ndocument.getElementById(\"out\").textContent = text;"
},
{
"id": "h42",
"l": "html",
"lv": 3,
"t": "Accessible Form (labels and ARIA)",
"d": "A form that screen readers can understand.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Accessible Form (labels and ARIA)</title>\n</head>\n<body>\n<form aria-labelledby=\"ftitle\">\n  <h2 id=\"ftitle\">Contact us</h2>\n  <label for=\"nm\">Name</label>\n  <input id=\"nm\" type=\"text\" required aria-required=\"true\"><br><br>\n  <label for=\"em\">Email</label>\n  <input id=\"em\" type=\"email\" aria-describedby=\"emhelp\">\n  <small id=\"emhelp\">We never share your e-mail.</small><br><br>\n  <button type=\"submit\" aria-label=\"Send the contact form\">Send</button>\n</form>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h43",
"l": "html",
"lv": 3,
"t": "Responsive Image with picture",
"d": "The browser picks the best image for the screen size.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Responsive Image with picture</title>\n</head>\n<body>\n<picture>\n  <source media=\"(min-width: 700px)\" srcset=\"https://picsum.photos/id/1/600/250\">\n  <source media=\"(min-width: 400px)\" srcset=\"https://picsum.photos/id/2/400/200\">\n  <img src=\"https://picsum.photos/id/3/250/150\" alt=\"Responsive picture\" style=\"max-width:100%\">\n</picture>\n<p>Resize the output panel – a different picture is shown.</p>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h44",
"l": "html",
"lv": 3,
"t": "Complete head with SEO meta tags",
"d": "Everything a professional page puts in <head>.",
"html": "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n  <meta charset=\"UTF-8\">\n  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">\n  <title>COPA Courses | ITI Pune</title>\n  <meta name=\"description\" content=\"Learn COPA trade – MS Office, HTML, Python.\">\n  <meta name=\"keywords\" content=\"COPA, ITI, HTML, Python\">\n  <meta name=\"author\" content=\"ITI Pune\">\n  <meta property=\"og:title\" content=\"COPA Courses\">\n  <link rel=\"icon\" href=\"favicon.ico\">\n</head>\n<body>\n  <h1>Open the code to see the head section</h1>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h45",
"l": "html",
"lv": 3,
"t": "contenteditable Notes",
"d": "Make any element editable in the browser.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>contenteditable Notes</title>\n</head>\n<body>\n<h3>Click the box and type</h3>\n<div contenteditable=\"true\" style=\"border:2px dashed #1554e0; padding:12px; min-height:80px\">\n  You can edit this text…\n</div>\n<p contenteditable=\"true\"><b>This paragraph</b> is also editable.</p>\n</body>\n</html>",
"css": "",
"js": ""
},
{
"id": "h46",
"l": "html",
"lv": 3,
"t": "dialog Element (Popup)",
"d": "A built-in popup box.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>dialog Element (Popup)</title>\n</head>\n<body>\n<button id=\"open\">Open dialog</button>\n<dialog id=\"dlg\">\n  <h3>Hello!</h3>\n  <p>This is an HTML dialog box.</p>\n  <button id=\"close\">Close</button>\n</dialog>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "const d = document.getElementById(\"dlg\");\ndocument.getElementById(\"open\").onclick = () => d.showModal();\ndocument.getElementById(\"close\").onclick = () => d.close();"
},
{
"id": "h47",
"l": "html",
"lv": 3,
"t": "template Element",
"d": "Hidden HTML that JavaScript copies again and again.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>template Element</title>\n</head>\n<body>\n<template id=\"card\">\n  <div style=\"border:1px solid #ccc; padding:8px; margin:6px; border-radius:8px\">\n    <b class=\"name\"></b> – <span class=\"trade\"></span>\n  </div>\n</template>\n<div id=\"list\"></div>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "const data = [[\"Amit\", \"COPA\"], [\"Neha\", \"Electrician\"], [\"Ravi\", \"Fitter\"]];\nconst tpl = document.getElementById(\"card\");\ndata.forEach(([name, trade]) => {\n  const c = tpl.content.cloneNode(true);\n  c.querySelector(\".name\").textContent = name;\n  c.querySelector(\".trade\").textContent = trade;\n  document.getElementById(\"list\").appendChild(c);\n});"
},
{
"id": "h48",
"l": "html",
"lv": 3,
"t": "Drag and Drop",
"d": "draggable elements dropped into a box.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Drag and Drop</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<p>Drag the items into the box:</p>\n<span draggable=\"true\" id=\"i1\" class=\"item\">HTML</span>\n<span draggable=\"true\" id=\"i2\" class=\"item\">CSS</span>\n<span draggable=\"true\" id=\"i3\" class=\"item\">JS</span>\n<div id=\"box\">Drop here</div>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": ".item { display: inline-block; padding: 8px 14px; margin: 4px; background: #1554e0; color: #fff; border-radius: 6px; cursor: move; }\n#box { margin-top: 14px; min-height: 80px; border: 3px dashed #999; padding: 10px; }",
"js": "document.querySelectorAll(\".item\").forEach(el =>\n  el.addEventListener(\"dragstart\", e => e.dataTransfer.setData(\"text\", el.id)));\nconst box = document.getElementById(\"box\");\nbox.addEventListener(\"dragover\", e => e.preventDefault());\nbox.addEventListener(\"drop\", e => {\n  e.preventDefault();\n  box.appendChild(document.getElementById(e.dataTransfer.getData(\"text\")));\n});"
},
{
"id": "h49",
"l": "html",
"lv": 3,
"t": "Product Landing Page",
"d": "A complete one-page product site.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Product Landing Page</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<header><h1>SmartPen</h1>\n<nav><a href=\"#f\">Features</a> <a href=\"#p\">Price</a></nav>\n</header>\n<section class=\"hero\"><h2>Write smarter, not harder</h2>\n<p>The pen that saves your notes to the phone.</p>\n<a class=\"btn\" href=\"#p\">Buy now</a></section>\n<section id=\"f\" class=\"grid\">\n  <div><h3>✍ Smooth</h3>\n<p>Writes on any paper.</p>\n</div>\n  <div><h3>☁ Cloud</h3>\n<p>Notes saved online.</p>\n</div>\n  <div><h3>🔋 10 days</h3>\n<p>Long battery life.</p>\n</div>\n</section>\n<section id=\"p\" class=\"price\"><h2>₹ 1,499 only</h2>\n</section>\n<footer>&copy; 2026 SmartPen</footer>\n</body>\n</html>",
"css": "body { margin: 0; font-family: Arial; }\nheader { display: flex; justify-content: space-between; align-items: center; padding: 10px 20px; background: #0b1f4d; color: #fff; }\nheader a { color: #fff; margin-left: 12px; }\n.hero { text-align: center; padding: 40px 20px; background: linear-gradient(135deg, #1554e0, #7b3fe4); color: #fff; }\n.btn { background: #ffc21a; color: #000; padding: 10px 20px; border-radius: 30px; text-decoration: none; }\n.grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; padding: 20px; }\n.grid div { background: #f3f6fc; padding: 12px; border-radius: 10px; text-align: center; }\n.price { text-align: center; color: #18a957; }\nfooter { text-align: center; padding: 10px; background: #eee; }",
"js": ""
},
{
"id": "h50",
"l": "html",
"lv": 3,
"t": "College Website Home Page",
"d": "A complete multi-section home page – the final HTML project.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>College Website Home Page</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<header class=\"top\">\n  <h1>Govt. ITI Pune</h1>\n  <nav><a href=\"#\">Home</a><a href=\"#courses\">Courses</a><a href=\"#notice\">Notices</a><a href=\"#contact\">Contact</a></nav>\n</header>\n<marquee>Admissions open for 2026–27 – apply online!</marquee>\n<main>\n  <section id=\"courses\">\n    <h2>Our Courses</h2>\n    <table><tr><th>Trade</th><th>Duration</th><th>Seats</th></tr>\n      <tr><td>COPA</td><td>1 Year</td><td>48</td></tr>\n      <tr><td>Electrician</td><td>2 Years</td><td>40</td></tr></table>\n  </section>\n  <aside id=\"notice\"><h2>Notices</h2>\n<ul><li>Exam from 10 Dec</li><li>Holiday on 25 Dec</li></ul>\n</aside>\n</main>\n<section id=\"contact\"><h2>Contact</h2>\n  <form><input placeholder=\"Name\"> <input type=\"email\" placeholder=\"Email\"> <button>Send</button></form>\n</section>\n<footer>&copy; 2026 Govt. ITI Pune</footer>\n</body>\n</html>",
"css": "body { margin: 0; font-family: Arial; background: #f3f6fc; }\n.top { background: #0b1f4d; color: #fff; padding: 12px 20px; }\n.top nav a { color: #ffc21a; margin-right: 14px; text-decoration: none; }\nmain { display: flex; gap: 16px; padding: 16px; flex-wrap: wrap; }\n#courses { flex: 2; } #notice { flex: 1; background: #fff8e1; padding: 10px; border-radius: 8px; }\ntable { border-collapse: collapse; width: 100%; background: #fff; }\nth, td { border: 1px solid #ccc; padding: 8px; } th { background: #1554e0; color: #fff; }\n#contact { padding: 0 16px 16px; }\nfooter { text-align: center; background: #0b1f4d; color: #fff; padding: 10px; }",
"js": ""
},
{
"id": "c1",
"l": "css",
"lv": 1,
"t": "Three Ways to Add CSS",
"d": "Inline style, internal <style> and an external file (style.css).",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Three Ways to Add CSS</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<style>\n  .internal { color: green; }\n</style>\n<p style=\"color: red;\">1. Inline CSS (style attribute)</p>\n<p class=\"internal\">2. Internal CSS (style tag)</p>\n<p class=\"external\">3. External CSS (style.css file)</p>\n</body>\n</html>",
"css": ".external { color: blue; font-weight: bold; }",
"js": ""
},
{
"id": "c2",
"l": "css",
"lv": 1,
"t": "CSS Selectors",
"d": "Element, class, id, group and universal selectors.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>CSS Selectors</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<h2>Element selector</h2>\n<p class=\"note\">Class selector</p>\n<p id=\"special\">ID selector</p>\n<h3>Group selector</h3>\n<h4>Group selector</h4>\n</body>\n</html>",
"css": "* { font-family: Arial, sans-serif; }   /* universal */\nh2 { color: #1554e0; }                       /* element */\n.note { background: #fff3cd; padding: 6px; } /* class   */\n#special { color: #fff; background: #e5383b; padding: 6px; } /* id */\nh3, h4 { color: #18a957; }                   /* group   */",
"js": ""
},
{
"id": "c3",
"l": "css",
"lv": 1,
"t": "Colours in CSS",
"d": "Colour names, HEX, RGB, RGBA and HSL.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Colours in CSS</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<p class=\"c1\">Colour name: tomato</p>\n<p class=\"c2\">HEX: #1554e0</p>\n<p class=\"c3\">RGB: rgb(24, 169, 87)</p>\n<p class=\"c4\">RGBA: semi-transparent</p>\n<p class=\"c5\">HSL: hsl(280, 70%, 50%)</p>\n</body>\n</html>",
"css": "p { padding: 8px; color: #fff; }\n.c1 { background: tomato; }\n.c2 { background: #1554e0; }\n.c3 { background: rgb(24, 169, 87); }\n.c4 { background: rgba(0, 0, 0, 0.5); }\n.c5 { background: hsl(280, 70%, 50%); }",
"js": ""
},
{
"id": "c4",
"l": "css",
"lv": 1,
"t": "Backgrounds and Gradients",
"d": "Background colour, image, linear and radial gradients.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Backgrounds and Gradients</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"b1\">Solid colour</div>\n<div class=\"b2\">Linear gradient</div>\n<div class=\"b3\">Radial gradient</div>\n<div class=\"b4\">Background image</div>\n</body>\n</html>",
"css": "div { height: 70px; margin: 8px 0; color: #fff; font: bold 18px Arial; display: flex; align-items: center; justify-content: center; border-radius: 10px; }\n.b1 { background-color: #0b1f4d; }\n.b2 { background: linear-gradient(90deg, #1554e0, #7b3fe4); }\n.b3 { background: radial-gradient(circle, #ffc21a, #e5383b); }\n.b4 { background: url(\"https://picsum.photos/600/100\") center / cover; }",
"js": ""
},
{
"id": "c5",
"l": "css",
"lv": 1,
"t": "Font Properties",
"d": "font-family, size, weight, style and line-height.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Font Properties</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<p class=\"f1\">Arial, 20px, bold</p>\n<p class=\"f2\">Georgia, italic</p>\n<p class=\"f3\">Courier New – monospace for code</p>\n<p class=\"f4\">Line height 2 – more space between lines. More space between lines. More space between lines.</p>\n</body>\n</html>",
"css": ".f1 { font-family: Arial; font-size: 20px; font-weight: bold; }\n.f2 { font-family: Georgia, serif; font-style: italic; font-size: 18px; }\n.f3 { font-family: \"Courier New\", monospace; }\n.f4 { line-height: 2; width: 260px; }",
"js": ""
},
{
"id": "c6",
"l": "css",
"lv": 1,
"t": "Text Properties",
"d": "Alignment, decoration, transform, spacing and indent.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Text Properties</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<p class=\"t1\">Centre aligned</p>\n<p class=\"t2\">Underlined and overlined</p>\n<p class=\"t3\">uppercase text</p>\n<p class=\"t4\">Letter spacing</p>\n<p class=\"t5\">Text indent – the first line moves to the right. This is a long paragraph to show the indent.</p>\n</body>\n</html>",
"css": ".t1 { text-align: center; }\n.t2 { text-decoration: underline overline; }\n.t3 { text-transform: uppercase; }\n.t4 { letter-spacing: 6px; word-spacing: 10px; }\n.t5 { text-indent: 40px; width: 300px; }",
"js": ""
},
{
"id": "c7",
"l": "css",
"lv": 1,
"t": "Border Styles",
"d": "Solid, dashed, dotted, double and more.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Border Styles</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<p class=\"b1\">solid</p>\n<p class=\"b2\">dashed</p>\n<p class=\"b3\">dotted</p>\n<p class=\"b4\">double</p>\n<p class=\"b5\">groove</p>\n<p class=\"b6\">different sides</p>\n</body>\n</html>",
"css": "p { padding: 8px; width: 200px; }\n.b1 { border: 3px solid #1554e0; }\n.b2 { border: 3px dashed #e5383b; }\n.b3 { border: 3px dotted #18a957; }\n.b4 { border: 6px double #7b3fe4; }\n.b5 { border: 6px groove #ffc21a; }\n.b6 { border-top: 4px solid red; border-right: 4px dashed blue; border-bottom: 4px dotted green; border-left: 4px double orange; }",
"js": ""
},
{
"id": "c8",
"l": "css",
"lv": 1,
"t": "Rounded Corners and Shapes",
"d": "border-radius makes rounded boxes, circles and pills.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Rounded Corners and Shapes</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"box r1\">8px</div>\n<div class=\"box r2\">Circle</div>\n<div class=\"box r3\">Pill button</div>\n<div class=\"box r4\">Leaf</div>\n</body>\n</html>",
"css": ".box { display: inline-flex; align-items: center; justify-content: center; margin: 8px; background: #1554e0; color: #fff; width: 100px; height: 100px; }\n.r1 { border-radius: 8px; }\n.r2 { border-radius: 50%; }\n.r3 { border-radius: 50px; width: 160px; height: 50px; }\n.r4 { border-radius: 0 50%; }",
"js": ""
},
{
"id": "c9",
"l": "css",
"lv": 1,
"t": "Box Model – Margin and Padding",
"d": "Content + padding + border + margin.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Box Model – Margin and Padding</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"box\">Content</div>\n<p>Blue = padding, black line = border, space outside = margin.</p>\n</body>\n</html>",
"css": ".box {\n  width: 150px;\n  padding: 20px;          /* inside space  */\n  border: 5px solid #000; /* the line      */\n  margin: 30px;           /* outside space */\n  background: #cfe0ff;\n  background-clip: content-box;\n  box-shadow: 0 0 0 20px #8fb3ff inset;\n}",
"js": ""
},
{
"id": "c10",
"l": "css",
"lv": 1,
"t": "Width, Height and box-sizing",
"d": "content-box vs border-box.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Width, Height and box-sizing</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"a\">content-box (default)</div>\n<div class=\"b\">border-box</div>\n<p>Both have width 200px and padding 20px – which one is wider?</p>\n</body>\n</html>",
"css": "div { width: 200px; padding: 20px; border: 4px solid #1554e0; margin: 10px 0; background: #e6eeff; }\n.a { box-sizing: content-box; }\n.b { box-sizing: border-box; }",
"js": ""
},
{
"id": "c11",
"l": "css",
"lv": 1,
"t": "display: block, inline, inline-block",
"d": "How elements sit next to each other.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>display: block, inline, inline-block</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<h4>block</h4>\n<span class=\"blk\">A</span><span class=\"blk\">B</span>\n<h4>inline</h4>\n<div class=\"inl\">A</div>\n<div class=\"inl\">B</div>\n<h4>inline-block</h4>\n<div class=\"ib\">A</div>\n<div class=\"ib\">B</div>\n<h4>none</h4>\n<div style=\"display:none\">Hidden</div>\n<p>(nothing is shown)</p>\n</body>\n</html>",
"css": ".blk { display: block; background: #ffd6d6; margin: 4px; }\n.inl { display: inline; background: #d6ffe0; padding: 10px; }\n.ib  { display: inline-block; background: #d6e4ff; width: 80px; height: 50px; margin: 4px; }",
"js": ""
},
{
"id": "c12",
"l": "css",
"lv": 1,
"t": "Styling Lists",
"d": "Custom bullets, numbers and list position.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Styling Lists</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<ul class=\"u\"><li>Keyboard</li><li>Mouse</li><li>Scanner</li></ul>\n<ol class=\"o\"><li>Start</li><li>Process</li><li>End</li></ol>\n<ul class=\"none\"><li>No bullets</li><li>Menu item</li></ul>\n</body>\n</html>",
"css": ".u { list-style-type: square; color: #1554e0; }\n.o { list-style-type: upper-roman; list-style-position: inside; background: #f3f6fc; }\n.none { list-style: none; padding: 0; }\n.none li { background: #0b1f4d; color: #fff; margin: 4px 0; padding: 6px 10px; border-radius: 6px; width: 140px; }",
"js": ""
},
{
"id": "c13",
"l": "css",
"lv": 1,
"t": "Styling Links (:hover, :visited)",
"d": "Different colours for link states.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Styling Links (:hover, :visited)</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<p><a href=\"#\">Normal link</a></p>\n<p><a href=\"#\" class=\"btn\">Link as a button</a></p>\n</body>\n</html>",
"css": "a:link { color: #1554e0; }\na:visited { color: #7b3fe4; }\na:hover { color: #e5383b; text-decoration: none; }\na:active { color: orange; }\n.btn { display: inline-block; padding: 10px 18px; background: #18a957; color: #fff; border-radius: 8px; text-decoration: none; }\n.btn:hover { background: #0e7a3e; color: #fff; }",
"js": ""
},
{
"id": "c14",
"l": "css",
"lv": 1,
"t": "Styling Tables (Zebra Stripes)",
"d": "Borders, padding, header colour and striped rows.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Styling Tables (Zebra Stripes)</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<table>\n  <tr><th>Name</th><th>Trade</th><th>Marks</th></tr>\n  <tr><td>Amit</td><td>COPA</td><td>85</td></tr>\n  <tr><td>Neha</td><td>COPA</td><td>92</td></tr>\n  <tr><td>Ravi</td><td>Fitter</td><td>74</td></tr>\n  <tr><td>Pooja</td><td>COPA</td><td>88</td></tr>\n</table>\n</body>\n</html>",
"css": "table { border-collapse: collapse; width: 100%; font-family: Arial; }\nth, td { padding: 10px; border-bottom: 1px solid #ddd; text-align: left; }\nth { background: #0b1f4d; color: #fff; }\ntr:nth-child(even) { background: #f3f6fc; }\ntr:hover { background: #ffeaa7; }",
"js": ""
},
{
"id": "c15",
"l": "css",
"lv": 1,
"t": "Styling Form Elements",
"d": "Nice inputs, focus effect and buttons.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Styling Form Elements</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<form>\n  <input type=\"text\" placeholder=\"Your name\">\n  <input type=\"email\" placeholder=\"Your e-mail\">\n  <select><option>COPA</option><option>Electrician</option></select>\n  <button type=\"button\">Submit</button>\n</form>\n</body>\n</html>",
"css": "input, select { display: block; width: 260px; padding: 10px; margin: 8px 0; border: 2px solid #ccd6eb; border-radius: 8px; font-size: 15px; }\ninput:focus, select:focus { outline: none; border-color: #1554e0; box-shadow: 0 0 0 4px rgba(21, 84, 224, .15); }\nbutton { width: 282px; padding: 11px; background: #1554e0; color: #fff; border: 0; border-radius: 8px; font-size: 16px; cursor: pointer; }\nbutton:hover { background: #0b3fae; }",
"js": ""
},
{
"id": "c16",
"l": "css",
"lv": 1,
"t": "Box Shadow and Text Shadow",
"d": "Add depth to boxes and text.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Box Shadow and Text Shadow</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"card\">Box shadow</div>\n<h1 class=\"glow\">Text Shadow</h1>\n</body>\n</html>",
"css": ".card { width: 200px; padding: 30px; background: #fff; border-radius: 12px; box-shadow: 0 10px 25px rgba(0, 0, 0, .2); text-align: center; }\n.glow { font-size: 42px; color: #1554e0; text-shadow: 3px 3px 0 #ffc21a, 6px 6px 10px rgba(0, 0, 0, .3); }",
"js": ""
},
{
"id": "c17",
"l": "css",
"lv": 1,
"t": "Opacity and Transparency",
"d": "opacity vs rgba background.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Opacity and Transparency</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"wrap\">\n  <div class=\"o1\">opacity: 1</div>\n  <div class=\"o2\">opacity: 0.6</div>\n  <div class=\"o3\">opacity: 0.3</div>\n  <div class=\"o4\">rgba background (text stays solid)</div>\n</div>\n</body>\n</html>",
"css": ".wrap { background: url(\"https://picsum.photos/500/200\") center / cover; padding: 10px; }\n.wrap div { padding: 10px; margin: 6px; background: #1554e0; color: #fff; font-weight: bold; }\n.o2 { opacity: .6; } .o3 { opacity: .3; }\n.o4 { background: rgba(21, 84, 224, .4) !important; }",
"js": ""
},
{
"id": "c18",
"l": "css",
"lv": 1,
"t": "Overflow",
"d": "What happens when content is bigger than its box.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Overflow</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"box visible\">visible: text goes outside the box when it is too long for this small box.</div>\n<div class=\"box hidden\">hidden: extra text is cut off when it is too long for this small box.</div>\n<div class=\"box scroll\">scroll: scroll bars appear when the text is too long for this small box.</div>\n</body>\n</html>",
"css": ".box { width: 200px; height: 50px; border: 2px solid #1554e0; margin: 0 0 40px; }\n.hidden { overflow: hidden; } .scroll { overflow: auto; }",
"js": ""
},
{
"id": "c19",
"l": "css",
"lv": 1,
"t": "Position: relative and absolute",
"d": "Place an element exactly where you want.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Position: relative and absolute</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"parent\">\n  Parent (relative)\n  <div class=\"badge\">NEW</div>\n  <div class=\"moved\">relative: moved 20px</div>\n</div>\n</body>\n</html>",
"css": ".parent { position: relative; width: 280px; height: 150px; background: #e6eeff; padding: 10px; }\n.badge { position: absolute; top: -10px; right: -10px; background: #e5383b; color: #fff; padding: 4px 10px; border-radius: 20px; }\n.moved { position: relative; left: 20px; top: 20px; background: #ffc21a; width: 160px; }",
"js": ""
},
{
"id": "c20",
"l": "css",
"lv": 1,
"t": "Fixed and Sticky Header",
"d": "Headers that stay on screen while scrolling.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Fixed and Sticky Header</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<header>Sticky header – scroll down</header>\n<div class=\"content\">Scroll the output ↓</div>\n<div class=\"fab\">Fixed</div>\n</body>\n</html>",
"css": "header { position: sticky; top: 0; background: #0b1f4d; color: #fff; padding: 12px; }\n.content { height: 900px; padding: 10px; background: linear-gradient(#fff, #cfe0ff); }\n.fab { position: fixed; right: 16px; bottom: 16px; background: #e5383b; color: #fff; padding: 14px; border-radius: 50%; }",
"js": ""
},
{
"id": "c21",
"l": "css",
"lv": 2,
"t": "Float – Two Column Layout",
"d": "The old way to make columns.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Float – Two Column Layout</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"left\">Left column (float: left)</div>\n<div class=\"right\">Right column (float: right)</div>\n<div class=\"clear\">Footer (clear: both)</div>\n</body>\n</html>",
"css": ".left { float: left; width: 60%; background: #e6eeff; height: 120px; }\n.right { float: right; width: 38%; background: #fff3cd; height: 120px; }\n.clear { clear: both; background: #0b1f4d; color: #fff; padding: 8px; }",
"js": ""
},
{
"id": "c22",
"l": "css",
"lv": 2,
"t": "Flexbox Basics",
"d": "justify-content and align-items in a flex container.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Flexbox Basics</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"flex\"><div>1</div>\n<div>2</div>\n<div>3</div>\n</div>\n</body>\n</html>",
"css": ".flex {\n  display: flex;\n  justify-content: space-between;   /* horizontal */\n  align-items: center;              /* vertical   */\n  height: 150px;\n  background: #f3f6fc;\n  padding: 10px;\n}\n.flex div { width: 70px; height: 70px; background: #1554e0; color: #fff; display: flex; align-items: center; justify-content: center; font-size: 24px; border-radius: 10px; }",
"js": ""
},
{
"id": "c23",
"l": "css",
"lv": 2,
"t": "Centre Anything with Flexbox",
"d": "The easiest way to centre a box.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Centre Anything with Flexbox</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"page\"><div class=\"box\">I am in the centre</div>\n</div>\n</body>\n</html>",
"css": ".page { display: flex; justify-content: center; align-items: center; height: 250px; background: #0b1f4d; }\n.box { background: #ffc21a; padding: 24px; border-radius: 12px; font-weight: bold; }",
"js": ""
},
{
"id": "c24",
"l": "css",
"lv": 2,
"t": "Navigation Bar with Flexbox",
"d": "Logo on the left, menu on the right.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Navigation Bar with Flexbox</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<nav class=\"nav\">\n  <div class=\"logo\">COPA</div>\n  <ul><li><a href=\"#\">Home</a></li><li><a href=\"#\">Courses</a></li><li><a href=\"#\">Contact</a></li></ul>\n</nav>\n</body>\n</html>",
"css": ".nav { display: flex; justify-content: space-between; align-items: center; background: #0b1f4d; padding: 12px 20px; }\n.logo { color: #ffc21a; font: bold 22px Arial; }\n.nav ul { display: flex; gap: 18px; list-style: none; margin: 0; padding: 0; }\n.nav a { color: #fff; text-decoration: none; }\n.nav a:hover { color: #ffc21a; }",
"js": ""
},
{
"id": "c25",
"l": "css",
"lv": 2,
"t": "Wrapping Cards with Flexbox",
"d": "Cards that move to the next line on small screens.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Wrapping Cards with Flexbox</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"cards\">\n  <div class=\"card\">HTML</div>\n<div class=\"card\">CSS</div>\n<div class=\"card\">JS</div>\n  <div class=\"card\">Python</div>\n<div class=\"card\">SQL</div>\n<div class=\"card\">Excel</div>\n</div>\n</body>\n</html>",
"css": ".cards { display: flex; flex-wrap: wrap; gap: 12px; }\n.card { flex: 1 1 140px; padding: 30px 10px; text-align: center; background: linear-gradient(135deg, #1554e0, #7b3fe4); color: #fff; border-radius: 12px; font-weight: bold; }",
"js": ""
},
{
"id": "c26",
"l": "css",
"lv": 2,
"t": "CSS Grid Basics",
"d": "Rows and columns with grid.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>CSS Grid Basics</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"grid\"><div>1</div>\n<div>2</div>\n<div>3</div>\n<div>4</div>\n<div>5</div>\n<div>6</div>\n</div>\n</body>\n</html>",
"css": ".grid {\n  display: grid;\n  grid-template-columns: repeat(3, 1fr);   /* 3 equal columns */\n  gap: 10px;\n}\n.grid div { background: #18a957; color: #fff; padding: 20px; text-align: center; font-size: 22px; border-radius: 8px; }",
"js": ""
},
{
"id": "c27",
"l": "css",
"lv": 2,
"t": "Grid Template Areas Layout",
"d": "A full page layout with named areas.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Grid Template Areas Layout</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"layout\">\n  <header>Header</header>\n<nav>Menu</nav>\n<main>Main content</main>\n<aside>Ads</aside>\n<footer>Footer</footer>\n</div>\n</body>\n</html>",
"css": ".layout {\n  display: grid;\n  grid-template-areas: \"head head head\" \"nav main side\" \"foot foot foot\";\n  grid-template-columns: 120px 1fr 100px;\n  gap: 8px; min-height: 260px;\n}\nheader { grid-area: head; } nav { grid-area: nav; } main { grid-area: main; } aside { grid-area: side; } footer { grid-area: foot; }\n.layout > * { background: #e6eeff; padding: 10px; border-radius: 6px; }",
"js": ""
},
{
"id": "c28",
"l": "css",
"lv": 2,
"t": "Image Gallery with Grid",
"d": "A responsive photo gallery.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Image Gallery with Grid</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"gallery\">\n  <img src=\"https://picsum.photos/id/10/300/200\" alt=\"\"><img src=\"https://picsum.photos/id/20/300/200\" alt=\"\">\n  <img src=\"https://picsum.photos/id/30/300/200\" alt=\"\"><img src=\"https://picsum.photos/id/40/300/200\" alt=\"\">\n  <img src=\"https://picsum.photos/id/50/300/200\" alt=\"\"><img src=\"https://picsum.photos/id/60/300/200\" alt=\"\">\n</div>\n</body>\n</html>",
"css": ".gallery { display: grid; grid-template-columns: repeat(auto-fill, minmax(140px, 1fr)); gap: 8px; }\n.gallery img { width: 100%; height: 110px; object-fit: cover; border-radius: 8px; transition: transform .3s; }\n.gallery img:hover { transform: scale(1.05); }",
"js": ""
},
{
"id": "c29",
"l": "css",
"lv": 2,
"t": "Pseudo-elements ::before and ::after",
"d": "Add content with CSS only.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Pseudo-elements ::before and ::after</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<h2 class=\"title\">Important</h2>\n<p class=\"quote\">Practice makes a man perfect</p>\n<ul class=\"tick\"><li>HTML</li><li>CSS</li></ul>\n</body>\n</html>",
"css": ".title::before { content: \"★ \"; color: #ffc21a; }\n.title::after { content: \" ★\"; color: #ffc21a; }\n.quote::before { content: \"“\"; font-size: 30px; color: #1554e0; }\n.quote::after { content: \"”\"; font-size: 30px; color: #1554e0; }\n.tick { list-style: none; } .tick li::before { content: \"✔ \"; color: #18a957; }",
"js": ""
},
{
"id": "c30",
"l": "css",
"lv": 2,
"t": "nth-child Selectors",
"d": "Style odd, even and every 3rd item.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>nth-child Selectors</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<ul>\n  <li>Item 1</li><li>Item 2</li><li>Item 3</li><li>Item 4</li><li>Item 5</li><li>Item 6</li>\n</ul>\n</body>\n</html>",
"css": "li { padding: 6px; list-style: none; }\nli:nth-child(odd) { background: #f3f6fc; }\nli:nth-child(3n) { color: #e5383b; font-weight: bold; }\nli:first-child { border-top: 3px solid #1554e0; }\nli:last-child { border-bottom: 3px solid #1554e0; }",
"js": ""
},
{
"id": "c31",
"l": "css",
"lv": 2,
"t": "Hover Effects on Buttons",
"d": "Colour, lift and outline effects on hover.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Hover Effects on Buttons</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<button class=\"b1\">Colour</button>\n<button class=\"b2\">Lift</button>\n<button class=\"b3\">Outline</button>\n</body>\n</html>",
"css": "button { padding: 12px 22px; margin: 6px; border: 2px solid #1554e0; border-radius: 8px; font-size: 16px; cursor: pointer; transition: all .3s; }\n.b1 { background: #1554e0; color: #fff; } .b1:hover { background: #e5383b; border-color: #e5383b; }\n.b2 { background: #18a957; color: #fff; border-color: #18a957; } .b2:hover { transform: translateY(-5px); box-shadow: 0 8px 16px rgba(0, 0, 0, .25); }\n.b3 { background: transparent; color: #1554e0; } .b3:hover { background: #1554e0; color: #fff; }",
"js": ""
},
{
"id": "c32",
"l": "css",
"lv": 2,
"t": "Transitions",
"d": "Smooth change from one style to another.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Transitions</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"box\">Hover me</div>\n</body>\n</html>",
"css": ".box {\n  width: 120px; height: 120px; background: #1554e0; color: #fff;\n  display: flex; align-items: center; justify-content: center; border-radius: 10px;\n  transition: width 1s, background 1s, border-radius 1s;\n}\n.box:hover { width: 280px; background: #e5383b; border-radius: 60px; }",
"js": ""
},
{
"id": "c33",
"l": "css",
"lv": 2,
"t": "Transform – rotate, scale, skew, translate",
"d": "Change the shape and position of elements.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Transform – rotate, scale, skew, translate</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"t r\">rotate</div>\n<div class=\"t s\">scale</div>\n<div class=\"t k\">skew</div>\n<div class=\"t m\">translate</div>\n</body>\n</html>",
"css": ".t { display: inline-flex; width: 90px; height: 90px; margin: 20px; align-items: center; justify-content: center; background: #7b3fe4; color: #fff; }\n.r { transform: rotate(20deg); }\n.s { transform: scale(1.2); }\n.k { transform: skew(15deg, 5deg); }\n.m { transform: translate(20px, 20px); }",
"js": ""
},
{
"id": "c34",
"l": "css",
"lv": 2,
"t": "Gradient Buttons",
"d": "Beautiful buttons using gradients.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Gradient Buttons</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<button class=\"g1\">Download</button>\n<button class=\"g2\">Subscribe</button>\n<button class=\"g3\">Register</button>\n</body>\n</html>",
"css": "button { border: 0; color: #fff; padding: 14px 26px; margin: 6px; border-radius: 40px; font: bold 16px Arial; cursor: pointer; box-shadow: 0 8px 16px rgba(0, 0, 0, .2); }\n.g1 { background: linear-gradient(135deg, #1554e0, #00c6ff); }\n.g2 { background: linear-gradient(135deg, #e5383b, #ff8a00); }\n.g3 { background: linear-gradient(135deg, #18a957, #a8e063); }",
"js": ""
},
{
"id": "c35",
"l": "css",
"lv": 2,
"t": "CSS Variables (Custom Properties)",
"d": "Change a colour in one place – everywhere updates.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>CSS Variables (Custom Properties)</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"card\"><h2>Title</h2>\n<p>Text</p>\n<button>Button</button></div>\n</body>\n</html>",
"css": ":root { --main: #e5383b; --radius: 14px; }   /* change --main and see */\n.card { border: 3px solid var(--main); border-radius: var(--radius); padding: 16px; width: 220px; }\n.card h2 { color: var(--main); }\n.card button { background: var(--main); color: #fff; border: 0; padding: 8px 16px; border-radius: var(--radius); }",
"js": ""
},
{
"id": "c36",
"l": "css",
"lv": 2,
"t": "Media Queries – Responsive Design",
"d": "Different layout on mobile and desktop.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Media Queries – Responsive Design</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"row\"><div>Box 1</div>\n<div>Box 2</div>\n<div>Box 3</div>\n</div>\n<p>Make the output panel narrow – the boxes stack.</p>\n</body>\n</html>",
"css": ".row { display: flex; gap: 10px; }\n.row div { flex: 1; padding: 20px; background: #1554e0; color: #fff; text-align: center; }\n@media (max-width: 500px) {\n  .row { flex-direction: column; }\n  .row div { background: #e5383b; }\n}",
"js": ""
},
{
"id": "c37",
"l": "css",
"lv": 2,
"t": "Dropdown Menu (CSS only)",
"d": "A menu that opens on hover.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Dropdown Menu (CSS only)</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<nav><ul class=\"menu\">\n  <li><a href=\"#\">Home</a></li>\n  <li><a href=\"#\">Courses ▾</a>\n    <ul class=\"sub\"><li><a href=\"#\">COPA</a></li><li><a href=\"#\">Electrician</a></li><li><a href=\"#\">Fitter</a></li></ul>\n  </li>\n  <li><a href=\"#\">Contact</a></li>\n</ul>\n</nav>\n</body>\n</html>",
"css": ".menu { list-style: none; margin: 0; padding: 0; display: flex; background: #0b1f4d; }\n.menu > li { position: relative; }\n.menu a { display: block; padding: 12px 18px; color: #fff; text-decoration: none; }\n.menu a:hover { background: #1554e0; }\n.sub { display: none; position: absolute; top: 100%; left: 0; list-style: none; padding: 0; background: #10296a; min-width: 150px; }\n.menu li:hover .sub { display: block; }",
"js": ""
},
{
"id": "c38",
"l": "css",
"lv": 2,
"t": "Tooltip (CSS only)",
"d": "A small hint box that appears on hover.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Tooltip (CSS only)</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<p>Hover over <span class=\"tip\" data-tip=\"Central Processing Unit\">CPU</span> and <span class=\"tip\" data-tip=\"Random Access Memory\">RAM</span>.</p>\n</body>\n</html>",
"css": ".tip { position: relative; border-bottom: 2px dotted #1554e0; cursor: help; }\n.tip::after {\n  content: attr(data-tip); position: absolute; bottom: 130%; left: 50%; transform: translateX(-50%);\n  background: #0b1f4d; color: #fff; padding: 6px 10px; border-radius: 6px; white-space: nowrap; font-size: 13px;\n  opacity: 0; pointer-events: none; transition: opacity .3s;\n}\n.tip:hover::after { opacity: 1; }\np { margin-top: 50px; }",
"js": ""
},
{
"id": "c39",
"l": "css",
"lv": 3,
"t": "Keyframe Animation – Bouncing Ball",
"d": "@keyframes moves the ball up and down.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Keyframe Animation – Bouncing Ball</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"ball\"></div>\n</body>\n</html>",
"css": ".ball { width: 60px; height: 60px; border-radius: 50%; background: radial-gradient(circle at 30% 30%, #ffd76a, #e5383b); margin: 20px auto; animation: bounce 1s infinite alternate ease-in; }\n@keyframes bounce {\n  from { transform: translateY(0); }\n  to   { transform: translateY(150px); }\n}",
"js": ""
},
{
"id": "c40",
"l": "css",
"lv": 3,
"t": "Loading Spinner",
"d": "A rotating loader made with borders.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Loading Spinner</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"spinner\"></div>\n<p>Loading…</p>\n</body>\n</html>",
"css": ".spinner { width: 60px; height: 60px; border: 6px solid #e6eeff; border-top-color: #1554e0; border-radius: 50%; animation: spin 1s linear infinite; margin: 20px auto; }\n@keyframes spin { to { transform: rotate(360deg); } }\np { text-align: center; font-family: Arial; }",
"js": ""
},
{
"id": "c41",
"l": "css",
"lv": 3,
"t": "Animated Progress Bars",
"d": "Skill bars that fill up.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Animated Progress Bars</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<p>HTML</p>\n<div class=\"bar\"><span style=\"--w:90%\"></span></div>\n<p>CSS</p>\n<div class=\"bar\"><span style=\"--w:75%\"></span></div>\n<p>JavaScript</p>\n<div class=\"bar\"><span style=\"--w:60%\"></span></div>\n</body>\n</html>",
"css": ".bar { height: 16px; background: #e6eeff; border-radius: 10px; overflow: hidden; }\n.bar span { display: block; height: 100%; width: var(--w); background: linear-gradient(90deg, #18a957, #1554e0); border-radius: 10px; animation: fill 2s ease-out; }\n@keyframes fill { from { width: 0; } }\np { margin: 10px 0 4px; font-family: Arial; }",
"js": ""
},
{
"id": "c42",
"l": "css",
"lv": 3,
"t": "3D Card Flip",
"d": "Hover to flip the card and see the back.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>3D Card Flip</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"scene\"><div class=\"card\">\n  <div class=\"face front\">HTML</div>\n  <div class=\"face back\">HyperText Markup Language</div>\n</div>\n</div>\n</body>\n</html>",
"css": ".scene { width: 220px; height: 140px; perspective: 800px; margin: 20px; }\n.card { width: 100%; height: 100%; position: relative; transform-style: preserve-3d; transition: transform .8s; }\n.scene:hover .card { transform: rotateY(180deg); }\n.face { position: absolute; inset: 0; backface-visibility: hidden; display: flex; align-items: center; justify-content: center; border-radius: 12px; color: #fff; font: bold 18px Arial; text-align: center; padding: 10px; }\n.front { background: #e44d26; }\n.back { background: #1554e0; transform: rotateY(180deg); }",
"js": ""
},
{
"id": "c43",
"l": "css",
"lv": 3,
"t": "Pricing Table",
"d": "Three plans with a highlighted middle plan.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Pricing Table</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"plans\">\n  <div class=\"plan\"><h3>Basic</h3>\n<p class=\"price\">₹199</p>\n<p>10 tests</p>\n<button>Choose</button></div>\n  <div class=\"plan best\"><h3>Standard</h3>\n<p class=\"price\">₹499</p>\n<p>50 tests</p>\n<button>Choose</button></div>\n  <div class=\"plan\"><h3>Premium</h3>\n<p class=\"price\">₹999</p>\n<p>Unlimited</p>\n<button>Choose</button></div>\n</div>\n</body>\n</html>",
"css": ".plans { display: flex; gap: 14px; justify-content: center; flex-wrap: wrap; font-family: Arial; }\n.plan { width: 160px; padding: 20px; text-align: center; border: 2px solid #e3e8f2; border-radius: 14px; }\n.best { border-color: #1554e0; transform: scale(1.08); box-shadow: 0 10px 25px rgba(21, 84, 224, .25); }\n.price { font-size: 28px; font-weight: bold; color: #1554e0; }\n.plan button { background: #1554e0; color: #fff; border: 0; padding: 8px 18px; border-radius: 20px; }",
"js": ""
},
{
"id": "c44",
"l": "css",
"lv": 3,
"t": "Glassmorphism Card",
"d": "Frosted-glass effect with backdrop-filter.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Glassmorphism Card</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"bg\"><div class=\"glass\"><h2>Glass Card</h2>\n<p>backdrop-filter: blur()</p>\n</div>\n</div>\n</body>\n</html>",
"css": ".bg { height: 260px; display: flex; align-items: center; justify-content: center; background: linear-gradient(135deg, #7b3fe4, #e5383b, #ffc21a); }\n.glass { padding: 24px 32px; color: #fff; border-radius: 16px; background: rgba(255, 255, 255, .18); border: 1px solid rgba(255, 255, 255, .4); backdrop-filter: blur(10px); box-shadow: 0 8px 30px rgba(0, 0, 0, .2); font-family: Arial; }",
"js": ""
},
{
"id": "c45",
"l": "css",
"lv": 3,
"t": "Dark Mode Toggle (CSS only)",
"d": "A checkbox switches the page to dark mode.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Dark Mode Toggle (CSS only)</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<input type=\"checkbox\" id=\"dark\">\n<div class=\"page\">\n  <label for=\"dark\" class=\"switch\">🌙 Dark mode</label>\n  <h2>Hello!</h2>\n<p>Click the button to change the theme.</p>\n</div>\n</body>\n</html>",
"css": "#dark { display: none; }\n.page { padding: 20px; background: #fff; color: #222; transition: all .4s; font-family: Arial; }\n.switch { cursor: pointer; padding: 8px 14px; border-radius: 20px; background: #0b1f4d; color: #fff; }\n#dark:checked + .page { background: #121826; color: #f1f1f1; }\n#dark:checked + .page .switch { background: #ffc21a; color: #000; }",
"js": ""
},
{
"id": "c46",
"l": "css",
"lv": 3,
"t": "Tabs (CSS only)",
"d": "Click a tab to show its content – using radio buttons.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Tabs (CSS only)</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"tabs\">\n  <input type=\"radio\" name=\"t\" id=\"t1\" checked><label for=\"t1\">HTML</label>\n  <input type=\"radio\" name=\"t\" id=\"t2\"><label for=\"t2\">CSS</label>\n  <input type=\"radio\" name=\"t\" id=\"t3\"><label for=\"t3\">JS</label>\n  <div class=\"c c1\">HTML gives structure.</div>\n  <div class=\"c c2\">CSS gives design.</div>\n  <div class=\"c c3\">JS gives actions.</div>\n</div>\n</body>\n</html>",
"css": ".tabs input { display: none; }\n.tabs label { display: inline-block; padding: 10px 18px; background: #e6eeff; cursor: pointer; border-radius: 8px 8px 0 0; }\n.c { display: none; padding: 16px; border: 2px solid #1554e0; }\n#t1:checked ~ .c1, #t2:checked ~ .c2, #t3:checked ~ .c3 { display: block; }\n#t1:checked + label, #t2:checked + label, #t3:checked + label { background: #1554e0; color: #fff; }",
"js": ""
},
{
"id": "c47",
"l": "css",
"lv": 3,
"t": "Styled Accordion",
"d": "Beautiful FAQ using details and summary.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Styled Accordion</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<details><summary>What is CSS?</summary><p>Cascading Style Sheets – used to design web pages.</p>\n</details>\n<details><summary>What is Flexbox?</summary><p>A one-dimensional layout system.</p>\n</details>\n<details><summary>What is Grid?</summary><p>A two-dimensional layout system.</p>\n</details>\n</body>\n</html>",
"css": "details { border: 1px solid #ccd6eb; border-radius: 10px; margin: 8px 0; overflow: hidden; font-family: Arial; }\nsummary { padding: 12px 16px; background: #f3f6fc; cursor: pointer; font-weight: bold; list-style: none; }\nsummary::after { content: \"+\"; float: right; }\ndetails[open] summary { background: #1554e0; color: #fff; }\ndetails[open] summary::after { content: \"−\"; }\ndetails p { padding: 0 16px; }",
"js": ""
},
{
"id": "c48",
"l": "css",
"lv": 3,
"t": "Vertical Timeline",
"d": "Events on a line with dots.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Vertical Timeline</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"timeline\">\n  <div class=\"ev\"><b>2024</b><p>Passed SSC</p>\n</div>\n  <div class=\"ev\"><b>2025</b><p>Joined ITI COPA</p>\n</div>\n  <div class=\"ev\"><b>2026</b><p>Got NTC certificate</p>\n</div>\n  <div class=\"ev\"><b>2027</b><p>First job!</p>\n</div>\n</div>\n</body>\n</html>",
"css": ".timeline { border-left: 4px solid #1554e0; margin-left: 20px; padding-left: 20px; font-family: Arial; }\n.ev { position: relative; margin-bottom: 18px; background: #f3f6fc; padding: 10px; border-radius: 8px; }\n.ev::before { content: \"\"; position: absolute; left: -31px; top: 12px; width: 14px; height: 14px; border-radius: 50%; background: #ffc21a; border: 3px solid #1554e0; }\n.ev p { margin: 4px 0 0; }",
"js": ""
},
{
"id": "c49",
"l": "css",
"lv": 3,
"t": "Responsive Landing Hero",
"d": "A full-width hero section that works on every screen.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Responsive Landing Hero</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<section class=\"hero\">\n  <div class=\"text\"><h1>Learn Coding at ITI</h1>\n<p>HTML, CSS, JavaScript and Python – from zero to projects.</p>\n<a href=\"#\">Start Free</a></div>\n  <img src=\"https://picsum.photos/id/0/400/300\" alt=\"Laptop\">\n</section>\n</body>\n</html>",
"css": ".hero { display: flex; align-items: center; gap: 24px; padding: 30px; background: linear-gradient(135deg, #0b1f4d, #1554e0); color: #fff; font-family: Arial; border-radius: 16px; }\n.text { flex: 1; } .hero h1 { font-size: clamp(24px, 5vw, 40px); margin: 0 0 10px; }\n.hero a { display: inline-block; margin-top: 10px; background: #ffc21a; color: #000; padding: 10px 22px; border-radius: 30px; text-decoration: none; font-weight: bold; }\n.hero img { width: 40%; border-radius: 12px; }\n@media (max-width: 600px) { .hero { flex-direction: column; text-align: center; } .hero img { width: 100%; } }",
"js": ""
},
{
"id": "c50",
"l": "css",
"lv": 3,
"t": "Complete Portfolio Page",
"d": "A personal portfolio – the final CSS project.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Complete Portfolio Page</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<header><h1>Sneha Patil</h1>\n<p>Web Designer · ITI COPA</p>\n</header>\n<section class=\"skills\"><span>HTML</span><span>CSS</span><span>JavaScript</span><span>Python</span></section>\n<section class=\"projects\">\n  <div class=\"p\"><h3>College Website</h3>\n<p>HTML + CSS</p>\n</div>\n  <div class=\"p\"><h3>Calculator</h3>\n<p>JavaScript</p>\n</div>\n  <div class=\"p\"><h3>Result System</h3>\n<p>Python</p>\n</div>\n</section>\n<footer>Contact: sneha@example.com</footer>\n</body>\n</html>",
"css": ":root { --c: #7b3fe4; }\nbody { margin: 0; font-family: Arial; background: #f7f5ff; }\nheader { text-align: center; padding: 40px 10px; background: linear-gradient(135deg, var(--c), #1554e0); color: #fff; }\nheader h1 { margin: 0; font-size: 36px; }\n.skills { display: flex; justify-content: center; gap: 10px; flex-wrap: wrap; padding: 16px; }\n.skills span { background: #fff; border: 2px solid var(--c); color: var(--c); padding: 6px 14px; border-radius: 20px; font-weight: bold; }\n.projects { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 14px; padding: 10px 20px; }\n.p { background: #fff; padding: 16px; border-radius: 14px; box-shadow: 0 6px 16px rgba(0, 0, 0, .08); transition: transform .3s; }\n.p:hover { transform: translateY(-6px); }\nfooter { text-align: center; padding: 16px; color: #666; }",
"js": ""
},
{
"id": "j1",
"l": "js",
"lv": 1,
"t": "Hello World and console.log",
"d": "Print messages to the console.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Hello World and console.log</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "console.log(\"Hello, World!\");\nconsole.log(\"Welcome to COPA JavaScript\");\nconsole.log(10 + 20);\nconsole.log(\"Sum of 5 and 7 is\", 5 + 7);"
},
{
"id": "j2",
"l": "js",
"lv": 1,
"t": "Variables – let, const, var",
"d": "Store values in variables.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Variables – let, const, var</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "let name = \"Amit\";        // can change\nconst trade = \"COPA\";     // cannot change\nvar age = 18;             // old style\n\nconsole.log(\"Name :\", name);\nconsole.log(\"Trade:\", trade);\nconsole.log(\"Age  :\", age);\n\nname = \"Neha\";            // let can be changed\nconsole.log(\"New name:\", name);"
},
{
"id": "j3",
"l": "js",
"lv": 1,
"t": "Data Types and typeof",
"d": "Number, string, boolean, undefined, null, object and array.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Data Types and typeof</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "console.log(typeof 25);          // number\nconsole.log(typeof 3.14);        // number\nconsole.log(typeof \"COPA\");      // string\nconsole.log(typeof true);        // boolean\nlet x;\nconsole.log(typeof x);           // undefined\nconsole.log(typeof null);        // object (a known JS quirk)\nconsole.log(typeof { a: 1 });    // object\nconsole.log(Array.isArray([1, 2, 3]));  // true"
},
{
"id": "j4",
"l": "js",
"lv": 1,
"t": "Arithmetic Operators",
"d": "+ − × ÷ remainder, power, ++ and --.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Arithmetic Operators</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "let a = 17, b = 5;\nconsole.log(\"a + b =\", a + b);\nconsole.log(\"a - b =\", a - b);\nconsole.log(\"a * b =\", a * b);\nconsole.log(\"a / b =\", a / b);\nconsole.log(\"a % b =\", a % b);     // remainder\nconsole.log(\"a ** 2 =\", a ** 2);   // power\na++;\nconsole.log(\"a after a++ =\", a);"
},
{
"id": "j5",
"l": "js",
"lv": 1,
"t": "Template Strings",
"d": "Insert variables in text with backticks ` `.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Template Strings</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "const name = \"Rahul\";\nconst marks = 87;\nconst total = 100;\nconsole.log(`Student: ${name}`);\nconsole.log(`Marks  : ${marks} / ${total}`);\nconsole.log(`Percent: ${(marks / total) * 100}%`);\nconsole.log(`Result : ${marks >= 40 ? \"PASS\" : \"FAIL\"}`);"
},
{
"id": "j6",
"l": "js",
"lv": 1,
"t": "if...else – Even or Odd",
"d": "Check whether a number is even or odd.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>if...else – Even or Odd</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "const numbers = [4, 7, 10, 13];\nfor (const n of numbers) {\n  if (n % 2 === 0) {\n    console.log(n + \" is Even\");\n  } else {\n    console.log(n + \" is Odd\");\n  }\n}"
},
{
"id": "j7",
"l": "js",
"lv": 1,
"t": "else if – Grade Calculator",
"d": "Give a grade from the percentage.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>else if – Grade Calculator</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "function grade(p) {\n  if (p >= 75) return \"A (Distinction)\";\n  else if (p >= 60) return \"B (First class)\";\n  else if (p >= 50) return \"C (Second class)\";\n  else if (p >= 40) return \"D (Pass)\";\n  else return \"F (Fail)\";\n}\n[92, 68, 55, 41, 30].forEach(p => console.log(p + \"% →\", grade(p)));"
},
{
"id": "j8",
"l": "js",
"lv": 1,
"t": "switch – Day Name",
"d": "Show the day name from a number.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>switch – Day Name</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "function dayName(n) {\n  switch (n) {\n    case 1: return \"Monday\";\n    case 2: return \"Tuesday\";\n    case 3: return \"Wednesday\";\n    case 4: return \"Thursday\";\n    case 5: return \"Friday\";\n    case 6: return \"Saturday\";\n    case 7: return \"Sunday\";\n    default: return \"Invalid day\";\n  }\n}\nfor (let i = 1; i <= 8; i++) console.log(i, dayName(i));"
},
{
"id": "j9",
"l": "js",
"lv": 1,
"t": "for Loop – 1 to 10",
"d": "Repeat code a fixed number of times.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>for Loop – 1 to 10</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "for (let i = 1; i <= 10; i++) {\n  console.log(i);\n}\nlet line = \"\";\nfor (let i = 2; i <= 20; i += 2) line += i + \" \";\nconsole.log(\"Even numbers:\", line);"
},
{
"id": "j10",
"l": "js",
"lv": 1,
"t": "while Loop – Sum of Digits",
"d": "Add the digits of a number.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>while Loop – Sum of Digits</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "let num = 45872;\nlet sum = 0;\nconst original = num;\nwhile (num > 0) {\n  sum += num % 10;          // last digit\n  num = Math.floor(num / 10); // remove last digit\n}\nconsole.log(\"Sum of digits of\", original, \"=\", sum);"
},
{
"id": "j11",
"l": "js",
"lv": 1,
"t": "do...while Loop",
"d": "Runs at least once, then checks the condition.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>do...while Loop</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "let i = 1;\ndo {\n  console.log(\"Count:\", i);\n  i++;\n} while (i <= 5);\n\nlet n = 100;\ndo {\n  console.log(\"This runs once even though n > 10\");\n} while (n < 10);"
},
{
"id": "j12",
"l": "js",
"lv": 1,
"t": "Multiplication Table",
"d": "Print the table of a number on the page.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Multiplication Table</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<h2>Table of <input id=\"n\" type=\"number\" value=\"7\" style=\"width:60px\"></h2>\n<pre id=\"out\"></pre>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "pre { font-size: 18px; }",
"js": "function show() {\n  const n = Number(document.getElementById(\"n\").value);\n  let text = \"\";\n  for (let i = 1; i <= 10; i++) text += `${n} x ${i} = ${n * i}\\n`;\n  document.getElementById(\"out\").textContent = text;\n}\ndocument.getElementById(\"n\").addEventListener(\"input\", show);\nshow();"
},
{
"id": "j13",
"l": "js",
"lv": 1,
"t": "Functions – Area of Circle",
"d": "Create and call a function with parameters.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Functions – Area of Circle</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "function areaOfCircle(radius) {\n  return Math.PI * radius * radius;\n}\nfunction areaOfRectangle(l, w) {\n  return l * w;\n}\nconsole.log(\"Circle r=7     :\", areaOfCircle(7).toFixed(2));\nconsole.log(\"Rectangle 5x8  :\", areaOfRectangle(5, 8));"
},
{
"id": "j14",
"l": "js",
"lv": 1,
"t": "Arrow Functions",
"d": "Short way to write functions.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Arrow Functions</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "const square = n => n * n;\nconst add = (a, b) => a + b;\nconst greet = name => `Hello ${name}!`;\nconst isAdult = age => age >= 18;\n\nconsole.log(square(9));\nconsole.log(add(15, 27));\nconsole.log(greet(\"Neha\"));\nconsole.log(isAdult(16), isAdult(21));"
},
{
"id": "j15",
"l": "js",
"lv": 1,
"t": "Arrays – push, pop, shift, unshift",
"d": "Add and remove items in an array.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Arrays – push, pop, shift, unshift</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "let subjects = [\"Word\", \"Excel\"];\nsubjects.push(\"PowerPoint\");    // add at end\nconsole.log(subjects);\nsubjects.unshift(\"Windows\");    // add at start\nconsole.log(subjects);\nsubjects.pop();                 // remove last\nconsole.log(subjects);\nsubjects.shift();               // remove first\nconsole.log(subjects, \"length =\", subjects.length);"
},
{
"id": "j16",
"l": "js",
"lv": 1,
"t": "Array – Sum and Average",
"d": "Loop through marks and find total, average, highest.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Array – Sum and Average</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "const marks = [78, 92, 65, 88, 71];\nlet total = 0;\nfor (const m of marks) total += m;\nconsole.log(\"Marks  :\", marks.join(\", \"));\nconsole.log(\"Total  :\", total);\nconsole.log(\"Average:\", (total / marks.length).toFixed(2));\nconsole.log(\"Highest:\", Math.max(...marks));\nconsole.log(\"Lowest :\", Math.min(...marks));"
},
{
"id": "j17",
"l": "js",
"lv": 1,
"t": "String Methods",
"d": "length, toUpperCase, slice, replace, split and more.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>String Methods</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "const s = \"Computer Operator\";\nconsole.log(s.length);\nconsole.log(s.toUpperCase());\nconsole.log(s.toLowerCase());\nconsole.log(s.slice(0, 8));\nconsole.log(s.indexOf(\"Operator\"));\nconsole.log(s.replace(\"Operator\", \"Programmer\"));\nconsole.log(s.split(\" \"));\nconsole.log(\"  hello  \".trim() + \"!\");\nconsole.log(s.includes(\"put\"));"
},
{
"id": "j18",
"l": "js",
"lv": 1,
"t": "Objects",
"d": "Store related data as key: value pairs.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Objects</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "const student = {\n  name: \"Pooja\",\n  roll: 12,\n  trade: \"COPA\",\n  marks: { theory: 82, practical: 90 }\n};\nconsole.log(student.name);\nconsole.log(student[\"trade\"]);\nconsole.log(\"Practical:\", student.marks.practical);\nstudent.city = \"Pune\";               // add a property\nfor (const key in student) console.log(key, \"→\", student[key]);"
},
{
"id": "j19",
"l": "js",
"lv": 1,
"t": "Math Object",
"d": "round, floor, ceil, sqrt, pow, random.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Math Object</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "console.log(Math.round(4.6));\nconsole.log(Math.floor(4.9));\nconsole.log(Math.ceil(4.1));\nconsole.log(Math.sqrt(144));\nconsole.log(Math.pow(2, 10));\nconsole.log(Math.abs(-25));\nconsole.log(Math.PI.toFixed(4));\nconsole.log(\"Dice:\", Math.floor(Math.random() * 6) + 1);"
},
{
"id": "j20",
"l": "js",
"lv": 1,
"t": "Date Object",
"d": "Show today's date and time.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Date Object</title>\n</head>\n<body>\n<h2 id=\"d\"></h2>\n<p id=\"t\"></p>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "const now = new Date();\nconst days = [\"Sunday\", \"Monday\", \"Tuesday\", \"Wednesday\", \"Thursday\", \"Friday\", \"Saturday\"];\ndocument.getElementById(\"d\").textContent =\n  days[now.getDay()] + \", \" + now.getDate() + \"/\" + (now.getMonth() + 1) + \"/\" + now.getFullYear();\ndocument.getElementById(\"t\").textContent = \"Time: \" + now.toLocaleTimeString();\nconsole.log(\"Year:\", now.getFullYear());"
},
{
"id": "j21",
"l": "js",
"lv": 1,
"t": "Factorial of a Number",
"d": "n! = 1 × 2 × 3 × … × n",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Factorial of a Number</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "function factorial(n) {\n  let f = 1;\n  for (let i = 2; i <= n; i++) f *= i;\n  return f;\n}\nfor (let n = 0; n <= 10; n++) console.log(n + \"! =\", factorial(n));"
},
{
"id": "j22",
"l": "js",
"lv": 2,
"t": "Prime Number Check",
"d": "A prime number has only two factors.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Prime Number Check</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "function isPrime(n) {\n  if (n < 2) return false;\n  for (let i = 2; i * i <= n; i++) if (n % i === 0) return false;\n  return true;\n}\nconst primes = [];\nfor (let n = 1; n <= 50; n++) if (isPrime(n)) primes.push(n);\nconsole.log(\"Primes up to 50:\", primes.join(\", \"));\nconsole.log(\"Is 97 prime?\", isPrime(97));"
},
{
"id": "j23",
"l": "js",
"lv": 2,
"t": "Fibonacci Series",
"d": "Each number is the sum of the two before it.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Fibonacci Series</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "let a = 0, b = 1;\nconst series = [a, b];\nfor (let i = 2; i < 15; i++) {\n  const c = a + b;\n  series.push(c);\n  a = b;\n  b = c;\n}\nconsole.log(series.join(\", \"));"
},
{
"id": "j24",
"l": "js",
"lv": 2,
"t": "Palindrome Check",
"d": "A word that reads the same backwards.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Palindrome Check</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "function isPalindrome(text) {\n  const clean = text.toLowerCase().replace(/[^a-z0-9]/g, \"\");\n  return clean === clean.split(\"\").reverse().join(\"\");\n}\n[\"madam\", \"racecar\", \"COPA\", \"Never odd or even\", \"12321\"].forEach(w =>\n  console.log(`\"${w}\" →`, isPalindrome(w) ? \"Palindrome\" : \"Not palindrome\"));"
},
{
"id": "j25",
"l": "js",
"lv": 2,
"t": "Reverse a Number",
"d": "Reverse the digits using a loop.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Reverse a Number</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "function reverse(n) {\n  let rev = 0;\n  while (n > 0) {\n    rev = rev * 10 + (n % 10);\n    n = Math.floor(n / 10);\n  }\n  return rev;\n}\nconsole.log(reverse(12345));\nconsole.log(reverse(9070));"
},
{
"id": "j26",
"l": "js",
"lv": 2,
"t": "Largest of Three Numbers",
"d": "Using if-else and Math.max.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Largest of Three Numbers</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "function largest(a, b, c) {\n  if (a >= b && a >= c) return a;\n  else if (b >= c) return b;\n  else return c;\n}\nconsole.log(largest(12, 45, 33));\nconsole.log(largest(99, 5, 70));\nconsole.log(\"Using Math.max:\", Math.max(12, 45, 33));"
},
{
"id": "j27",
"l": "js",
"lv": 2,
"t": "Leap Year Check",
"d": "Divisible by 4, but century years must be divisible by 400.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Leap Year Check</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "function isLeap(y) {\n  return (y % 4 === 0 && y % 100 !== 0) || y % 400 === 0;\n}\n[1900, 2000, 2024, 2026, 2028].forEach(y => console.log(y, isLeap(y) ? \"Leap year\" : \"Not a leap year\"));"
},
{
"id": "j28",
"l": "js",
"lv": 2,
"t": "map, filter and reduce",
"d": "Powerful array methods.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>map, filter and reduce</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "const marks = [45, 78, 32, 90, 66, 28];\nconst bonus = marks.map(m => m + 5);\nconst passed = marks.filter(m => m >= 40);\nconst total = marks.reduce((sum, m) => sum + m, 0);\nconsole.log(\"Marks  :\", marks);\nconsole.log(\"+5 each:\", bonus);\nconsole.log(\"Passed :\", passed);\nconsole.log(\"Total  :\", total);"
},
{
"id": "j29",
"l": "js",
"lv": 2,
"t": "Sorting Arrays",
"d": "Sort numbers and names, ascending and descending.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Sorting Arrays</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "const nums = [40, 3, 100, 25, 8];\nconsole.log([...nums].sort());                      // wrong for numbers!\nconsole.log([...nums].sort((a, b) => a - b));       // ascending\nconsole.log([...nums].sort((a, b) => b - a));       // descending\nconst names = [\"Ravi\", \"amit\", \"Neha\", \"Kiran\"];\nconsole.log(names.sort((a, b) => a.localeCompare(b)));"
},
{
"id": "j30",
"l": "js",
"lv": 2,
"t": "find, includes and indexOf",
"d": "Search inside arrays.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>find, includes and indexOf</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "const fruits = [\"apple\", \"banana\", \"mango\", \"grapes\"];\nconsole.log(fruits.includes(\"mango\"));\nconsole.log(fruits.indexOf(\"banana\"));\nconsole.log(fruits.indexOf(\"kiwi\"));\nconst students = [{ n: \"Amit\", m: 70 }, { n: \"Neha\", m: 92 }, { n: \"Ravi\", m: 55 }];\nconsole.log(students.find(s => s.m > 80));\nconsole.log(students.findIndex(s => s.n === \"Ravi\"));"
},
{
"id": "j31",
"l": "js",
"lv": 2,
"t": "Spread and Destructuring",
"d": "Copy, merge and unpack arrays and objects.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Spread and Destructuring</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "const a = [1, 2, 3], b = [4, 5];\nconst all = [...a, ...b];\nconsole.log(all);\nconst [first, second, ...rest] = all;\nconsole.log(first, second, rest);\nconst student = { name: \"Neha\", trade: \"COPA\", city: \"Pune\" };\nconst { name, trade } = student;\nconsole.log(name, trade);\nconst copy = { ...student, city: \"Mumbai\" };\nconsole.log(copy);"
},
{
"id": "j32",
"l": "js",
"lv": 2,
"t": "Classes and Objects",
"d": "Create a blueprint (class) and objects from it.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Classes and Objects</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "class Student {\n  constructor(name, marks) {\n    this.name = name;\n    this.marks = marks;\n  }\n  result() {\n    return this.marks >= 40 ? \"PASS\" : \"FAIL\";\n  }\n  show() {\n    console.log(`${this.name}: ${this.marks} → ${this.result()}`);\n  }\n}\nnew Student(\"Amit\", 78).show();\nnew Student(\"Ravi\", 35).show();"
},
{
"id": "j33",
"l": "js",
"lv": 2,
"t": "Simple Interest Calculator",
"d": "Read inputs from a form and show the answer.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Simple Interest Calculator</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<h2>Simple Interest</h2>\n<label>Principal ₹ <input id=\"p\" type=\"number\" value=\"10000\"></label><br><br>\n<label>Rate % <input id=\"r\" type=\"number\" value=\"8\"></label><br><br>\n<label>Years <input id=\"t\" type=\"number\" value=\"3\"></label><br><br>\n<button id=\"calc\">Calculate</button>\n<h3 id=\"res\"></h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "input { width: 120px; padding: 6px; } button { padding: 8px 18px; }",
"js": "document.getElementById(\"calc\").addEventListener(\"click\", () => {\n  const p = +document.getElementById(\"p\").value;\n  const r = +document.getElementById(\"r\").value;\n  const t = +document.getElementById(\"t\").value;\n  const si = (p * r * t) / 100;\n  document.getElementById(\"res\").textContent = `Interest = ₹${si}  |  Total = ₹${p + si}`;\n});"
},
{
"id": "j34",
"l": "js",
"lv": 2,
"t": "DOM Events – Change Text and Colour",
"d": "Change the page when a button is clicked.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>DOM Events – Change Text and Colour</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<h1 id=\"title\">Hello COPA</h1>\n<button id=\"b1\">Change text</button>\n<button id=\"b2\">Change colour</button>\n<button id=\"b3\">Hide / Show</button>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "button { margin: 4px; padding: 8px 14px; }",
"js": "const t = document.getElementById(\"title\");\ndocument.getElementById(\"b1\").onclick = () => t.textContent = \"Text changed by JavaScript!\";\ndocument.getElementById(\"b2\").onclick = () => {\n  const colors = [\"red\", \"green\", \"blue\", \"orange\", \"purple\"];\n  t.style.color = colors[Math.floor(Math.random() * colors.length)];\n};\ndocument.getElementById(\"b3\").onclick = () => t.style.display = t.style.display === \"none\" ? \"block\" : \"none\";"
},
{
"id": "j35",
"l": "js",
"lv": 2,
"t": "Counter App",
"d": "Increase, decrease and reset a number.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Counter App</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"box\"><h1 id=\"c\">0</h1>\n<button id=\"minus\">−</button><button id=\"reset\">Reset</button><button id=\"plus\">+</button></div>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": ".box { text-align: center; font-family: Arial; } h1 { font-size: 60px; margin: 10px; }\nbutton { font-size: 20px; padding: 8px 18px; margin: 4px; border-radius: 8px; border: 0; background: #1554e0; color: #fff; }",
"js": "let count = 0;\nconst show = () => {\n  const el = document.getElementById(\"c\");\n  el.textContent = count;\n  el.style.color = count > 0 ? \"green\" : count < 0 ? \"red\" : \"black\";\n};\ndocument.getElementById(\"plus\").onclick = () => { count++; show(); };\ndocument.getElementById(\"minus\").onclick = () => { count--; show(); };\ndocument.getElementById(\"reset\").onclick = () => { count = 0; show(); };"
},
{
"id": "j36",
"l": "js",
"lv": 2,
"t": "Form Validation",
"d": "Check the form with JavaScript before submitting.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Form Validation</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<form id=\"f\">\n  <input id=\"name\" placeholder=\"Name\"><br>\n  <input id=\"mobile\" placeholder=\"Mobile (10 digits)\"><br>\n  <input id=\"email\" placeholder=\"Email\"><br>\n  <button>Register</button>\n  <p id=\"msg\"></p>\n</form>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "input { display: block; margin: 6px 0; padding: 8px; width: 240px; }",
"js": "document.getElementById(\"f\").addEventListener(\"submit\", e => {\n  e.preventDefault();\n  const name = document.getElementById(\"name\").value.trim();\n  const mobile = document.getElementById(\"mobile\").value.trim();\n  const email = document.getElementById(\"email\").value.trim();\n  const msg = document.getElementById(\"msg\");\n  let error = \"\";\n  if (name.length < 3) error = \"Name must have at least 3 letters.\";\n  else if (!/^[0-9]{10}$/.test(mobile)) error = \"Mobile must be 10 digits.\";\n  else if (!/^\\S+@\\S+\\.\\S+$/.test(email)) error = \"Enter a valid e-mail.\";\n  msg.style.color = error ? \"red\" : \"green\";\n  msg.textContent = error || \"Registration successful!\";\n});"
},
{
"id": "j37",
"l": "js",
"lv": 2,
"t": "Digital Clock",
"d": "Update the time every second with setInterval.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Digital Clock</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div id=\"clock\"></div>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "#clock { font: bold 56px monospace; color: #18a957; background: #111; padding: 20px; text-align: center; border-radius: 12px; }",
"js": "function tick() {\n  const d = new Date();\n  const pad = n => String(n).padStart(2, \"0\");\n  document.getElementById(\"clock\").textContent = pad(d.getHours()) + \":\" + pad(d.getMinutes()) + \":\" + pad(d.getSeconds());\n}\ntick();\nsetInterval(tick, 1000);"
},
{
"id": "j38",
"l": "js",
"lv": 2,
"t": "Show / Hide Password",
"d": "Toggle the password field type.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Show / Hide Password</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<input type=\"password\" id=\"pw\" value=\"copa@2026\">\n<label><input type=\"checkbox\" id=\"show\"> Show password</label>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "#pw { padding: 8px; font-size: 16px; }",
"js": "document.getElementById(\"show\").addEventListener(\"change\", e => {\n  document.getElementById(\"pw\").type = e.target.checked ? \"text\" : \"password\";\n});"
},
{
"id": "j39",
"l": "js",
"lv": 3,
"t": "To-Do List App",
"d": "Add, complete and delete tasks.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>To-Do List App</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<h2>My Tasks</h2>\n<input id=\"task\" placeholder=\"New task\"><button id=\"add\">Add</button>\n<ul id=\"list\"></ul>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "li { padding: 6px; cursor: pointer; } li.done { text-decoration: line-through; color: gray; }\nli button { margin-left: 10px; color: red; border: 0; background: none; cursor: pointer; }\n#task { padding: 6px; }",
"js": "const list = document.getElementById(\"list\");\nfunction addTask(text) {\n  if (!text.trim()) return;\n  const li = document.createElement(\"li\");\n  li.textContent = text;\n  const del = document.createElement(\"button\");\n  del.textContent = \"✖\";\n  del.onclick = e => { e.stopPropagation(); li.remove(); };\n  li.onclick = () => li.classList.toggle(\"done\");\n  li.appendChild(del);\n  list.appendChild(li);\n}\ndocument.getElementById(\"add\").onclick = () => {\n  const box = document.getElementById(\"task\");\n  addTask(box.value);\n  box.value = \"\";\n};\n[\"Learn HTML\", \"Practice CSS\", \"Finish JS project\"].forEach(addTask);"
},
{
"id": "j40",
"l": "js",
"lv": 3,
"t": "Calculator App",
"d": "A working calculator with buttons.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Calculator App</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"calc\">\n  <input id=\"d\" readonly>\n  <div class=\"keys\"></div>\n</div>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": ".calc { width: 230px; background: #222; padding: 12px; border-radius: 14px; }\n#d { width: 100%; box-sizing: border-box; font-size: 26px; text-align: right; padding: 8px; margin-bottom: 8px; border: 0; border-radius: 6px; }\n.keys { display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; }\n.keys button { padding: 14px; font-size: 18px; border: 0; border-radius: 8px; cursor: pointer; }\n.keys .op { background: #ff9f0a; color: #fff; }",
"js": "const d = document.getElementById(\"d\");\n\"789/456*123-0.=+C\".split(\"\").forEach(k => {\n  const b = document.createElement(\"button\");\n  b.textContent = k;\n  if (\"/*-+=\".includes(k)) b.className = \"op\";\n  b.onclick = () => {\n    if (k === \"C\") d.value = \"\";\n    else if (k === \"=\") {\n      try { d.value = Function(\"return \" + d.value)(); } catch (e) { d.value = \"Error\"; }\n    } else d.value += k;\n  };\n  document.querySelector(\".keys\").appendChild(b);\n});"
},
{
"id": "j41",
"l": "js",
"lv": 3,
"t": "Temperature Converter",
"d": "Live Celsius ↔ Fahrenheit conversion.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Temperature Converter</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<label>Celsius <input id=\"c\" type=\"number\" value=\"37\"></label>\n<label>Fahrenheit <input id=\"f\" type=\"number\"></label>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "input { width: 100px; padding: 6px; margin: 6px; }",
"js": "const c = document.getElementById(\"c\"), f = document.getElementById(\"f\");\nc.addEventListener(\"input\", () => f.value = (c.value * 9 / 5 + 32).toFixed(1));\nf.addEventListener(\"input\", () => c.value = ((f.value - 32) * 5 / 9).toFixed(1));\nc.dispatchEvent(new Event(\"input\"));"
},
{
"id": "j42",
"l": "js",
"lv": 3,
"t": "BMI Calculator",
"d": "Body Mass Index with a health message.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>BMI Calculator</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<h2>BMI Calculator</h2>\nWeight (kg): <input id=\"w\" type=\"number\" value=\"60\"><br><br>\nHeight (cm): <input id=\"h\" type=\"number\" value=\"170\"><br><br>\n<button id=\"go\">Calculate</button>\n<h3 id=\"out\"></h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "input { width: 90px; padding: 6px; }",
"js": "document.getElementById(\"go\").onclick = () => {\n  const w = +document.getElementById(\"w\").value;\n  const h = +document.getElementById(\"h\").value / 100;\n  const bmi = w / (h * h);\n  let msg = bmi < 18.5 ? \"Underweight\" : bmi < 25 ? \"Normal\" : bmi < 30 ? \"Overweight\" : \"Obese\";\n  document.getElementById(\"out\").textContent = `BMI = ${bmi.toFixed(1)} (${msg})`;\n};\ndocument.getElementById(\"go\").click();"
},
{
"id": "j43",
"l": "js",
"lv": 3,
"t": "Quiz App",
"d": "Multiple choice quiz with score.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Quiz App</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div id=\"quiz\"></div>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "#quiz { font-family: Arial; max-width: 360px; } button { display: block; width: 100%; margin: 6px 0; padding: 10px; border: 1px solid #ccc; border-radius: 8px; background: #fff; cursor: pointer; text-align: left; }\nbutton:hover { background: #e6eeff; }",
"js": "const Q = [\n  { q: \"HTML stands for?\", o: [\"Hyper Text Markup Language\", \"High Tool Machine Language\", \"Home Text Make Language\"], a: 0 },\n  { q: \"Which tag makes a link?\", o: [\"<img>\", \"<a>\", \"<p>\"], a: 1 },\n  { q: \"Which language styles a web page?\", o: [\"Python\", \"CSS\", \"SQL\"], a: 1 }\n];\nlet i = 0, score = 0;\nfunction show() {\n  const box = document.getElementById(\"quiz\");\n  if (i === Q.length) { box.innerHTML = `<h2>Score: ${score} / ${Q.length}</h2>`; return; }\n  box.innerHTML = `<h3>Q${i + 1}. ${Q[i].q.replace(/</g, \"&lt;\")}</h3>`;\n  Q[i].o.forEach((opt, k) => {\n    const b = document.createElement(\"button\");\n    b.textContent = opt;\n    b.onclick = () => { if (k === Q[i].a) score++; i++; show(); };\n    box.appendChild(b);\n  });\n}\nshow();"
},
{
"id": "j44",
"l": "js",
"lv": 3,
"t": "Stopwatch",
"d": "Start, stop and reset with setInterval.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Stopwatch</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<h1 id=\"t\">00:00.0</h1>\n<button id=\"s\">Start</button><button id=\"p\">Stop</button><button id=\"r\">Reset</button>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "h1 { font-family: monospace; font-size: 48px; } button { padding: 8px 16px; margin: 3px; }",
"js": "let ms = 0, timer = null;\nconst show = () => {\n  const m = Math.floor(ms / 60000), s = Math.floor(ms / 1000) % 60, d = Math.floor(ms / 100) % 10;\n  document.getElementById(\"t\").textContent = String(m).padStart(2, \"0\") + \":\" + String(s).padStart(2, \"0\") + \".\" + d;\n};\ndocument.getElementById(\"s\").onclick = () => { if (!timer) timer = setInterval(() => { ms += 100; show(); }, 100); };\ndocument.getElementById(\"p\").onclick = () => { clearInterval(timer); timer = null; };\ndocument.getElementById(\"r\").onclick = () => { clearInterval(timer); timer = null; ms = 0; show(); };"
},
{
"id": "j45",
"l": "js",
"lv": 3,
"t": "Notes App with localStorage",
"d": "Saved notes stay after reloading the page.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Notes App with localStorage</title>\n</head>\n<body>\n<h2>My Notes</h2>\n<textarea id=\"note\" rows=\"5\" cols=\"40\" placeholder=\"Write something…\"></textarea><br>\n<button id=\"save\">Save</button> <button id=\"clear\">Clear</button> <span id=\"msg\"></span>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "const box = document.getElementById(\"note\");\ntry { box.value = localStorage.getItem(\"myNote\") || \"\"; } catch (e) {}\ndocument.getElementById(\"save\").onclick = () => {\n  try { localStorage.setItem(\"myNote\", box.value); } catch (e) {}\n  document.getElementById(\"msg\").textContent = \"Saved ✔\";\n};\ndocument.getElementById(\"clear\").onclick = () => {\n  box.value = \"\";\n  try { localStorage.removeItem(\"myNote\"); } catch (e) {}\n  document.getElementById(\"msg\").textContent = \"Cleared\";\n};"
},
{
"id": "j46",
"l": "js",
"lv": 3,
"t": "Live Search Filter",
"d": "Filter a list while typing.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Live Search Filter</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<input id=\"q\" placeholder=\"Search trade…\">\n<ul id=\"list\">\n  <li>COPA</li><li>Electrician</li><li>Fitter</li><li>Welder</li><li>Plumber</li>\n  <li>Mechanic Diesel</li><li>Electronics Mechanic</li><li>Draughtsman Civil</li>\n</ul>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "#q { padding: 8px; width: 220px; }",
"js": "document.getElementById(\"q\").addEventListener(\"input\", e => {\n  const q = e.target.value.toLowerCase();\n  document.querySelectorAll(\"#list li\").forEach(li => {\n    li.style.display = li.textContent.toLowerCase().includes(q) ? \"\" : \"none\";\n  });\n});"
},
{
"id": "j47",
"l": "js",
"lv": 3,
"t": "Dynamic Marks Table",
"d": "Build a table from an array of objects.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Dynamic Marks Table</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<h2>Result Sheet</h2>\n<table id=\"t\"></table>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "table { border-collapse: collapse; } th, td { border: 1px solid #999; padding: 6px 12px; }\nth { background: #1554e0; color: #fff; } .fail { color: red; font-weight: bold; }",
"js": "const data = [\n  { name: \"Amit\", theory: 72, practical: 88 },\n  { name: \"Neha\", theory: 91, practical: 95 },\n  { name: \"Ravi\", theory: 35, practical: 60 }\n];\nlet html = \"<tr><th>Name</th><th>Theory</th><th>Practical</th><th>Total</th><th>Result</th></tr>\";\ndata.forEach(s => {\n  const total = s.theory + s.practical;\n  const pass = s.theory >= 40 && s.practical >= 40;\n  html += `<tr><td>${s.name}</td><td>${s.theory}</td><td>${s.practical}</td><td>${total}</td><td class=\"${pass ? \"\" : \"fail\"}\">${pass ? \"PASS\" : \"FAIL\"}</td></tr>`;\n});\ndocument.getElementById(\"t\").innerHTML = html;"
},
{
"id": "j48",
"l": "js",
"lv": 3,
"t": "JSON – stringify and parse",
"d": "Convert objects to text and back.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>JSON – stringify and parse</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "const student = { name: \"Kiran\", trade: \"COPA\", marks: [78, 85, 90] };\nconst text = JSON.stringify(student);\nconsole.log(\"JSON text:\", text);\nconsole.log(\"Type:\", typeof text);\nconst obj = JSON.parse(text);\nconsole.log(\"Back to object:\", obj.name, obj.marks[1]);\nconsole.log(JSON.stringify(student, null, 2));"
},
{
"id": "j49",
"l": "js",
"lv": 3,
"t": "Promises and async / await",
"d": "Wait for a slow task without freezing the page.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Promises and async / await</title>\n</head>\n<body>\n<h3>Open the Console below to see the output ⬇</h3>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": "",
"js": "function download(file, seconds) {\n  return new Promise(resolve => {\n    setTimeout(() => resolve(file + \" downloaded\"), seconds * 1000);\n  });\n}\nasync function start() {\n  console.log(\"Start…\");\n  const a = await download(\"notes.pdf\", 1);\n  console.log(a);\n  const b = await download(\"video.mp4\", 1);\n  console.log(b);\n  console.log(\"All done!\");\n}\nstart();\nconsole.log(\"This line runs first (no waiting)\");"
},
{
"id": "j50",
"l": "js",
"lv": 3,
"t": "Image Slider",
"d": "Next / previous buttons and auto-play.",
"html": "<!DOCTYPE html>\n<html>\n<head>\n<meta charset=\"UTF-8\">\n<title>Image Slider</title>\n<link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n<div class=\"slider\">\n  <img id=\"img\" src=\"https://picsum.photos/id/1015/400/220\" alt=\"slide\">\n  <button id=\"prev\">❮</button><button id=\"next\">❯</button>\n  <p id=\"cap\"></p>\n</div>\n<script src=\"script.js\"></script>\n</body>\n</html>",
"css": ".slider { position: relative; width: 400px; max-width: 100%; }\n.slider img { width: 100%; border-radius: 10px; display: block; }\n.slider button { position: absolute; top: 40%; background: rgba(0,0,0,.5); color: #fff; border: 0; font-size: 22px; padding: 6px 12px; cursor: pointer; }\n#prev { left: 6px; } #next { right: 6px; } #cap { text-align: center; }",
"js": "const imgs = [1015, 1016, 1018, 1020];\nlet i = 0;\nfunction show() {\n  document.getElementById(\"img\").src = `https://picsum.photos/id/${imgs[i]}/400/220`;\n  document.getElementById(\"cap\").textContent = `Slide ${i + 1} of ${imgs.length}`;\n}\ndocument.getElementById(\"next\").onclick = () => { i = (i + 1) % imgs.length; show(); };\ndocument.getElementById(\"prev\").onclick = () => { i = (i - 1 + imgs.length) % imgs.length; show(); };\nsetInterval(() => document.getElementById(\"next\").click(), 3000);\nshow();"
},
{
"id": "p1",
"l": "py",
"lv": 1,
"t": "Hello World and print()",
"d": "Print text, numbers and many values.",
"py": "print(\"Hello, World!\")\nprint(\"Welcome to COPA Python\")\nprint(10 + 20)\nprint(\"Name:\", \"Amit\", \"Age:\", 18)\nprint(\"A\", \"B\", \"C\", sep=\"-\")\nprint(\"No new line\", end=\" ... \")\nprint(\"continued\")",
"out": "Hello, World!\nWelcome to COPA Python\n30\nName: Amit Age: 18\nA-B-C\nNo new line ... continued"
},
{
"id": "p2",
"l": "py",
"lv": 1,
"t": "Variables and Data Types",
"d": "int, float, str, bool and type().",
"py": "name = \"Neha\"\nage = 19\nheight = 5.4\nis_student = True\n\nprint(name, type(name))\nprint(age, type(age))\nprint(height, type(height))\nprint(is_student, type(is_student))",
"out": "Neha <class 'str'>\n19 <class 'int'>\n5.4 <class 'float'>\nTrue <class 'bool'>"
},
{
"id": "p3",
"l": "py",
"lv": 1,
"t": "Arithmetic Operators",
"d": "+ - * / // % ** in Python.",
"py": "a, b = 17, 5\nprint(\"a + b  =\", a + b)\nprint(\"a - b  =\", a - b)\nprint(\"a * b  =\", a * b)\nprint(\"a / b  =\", a / b)\nprint(\"a // b =\", a // b)   # floor division\nprint(\"a % b  =\", a % b)    # remainder\nprint(\"a ** 2 =\", a ** 2)   # power",
"out": "a + b  = 22\na - b  = 12\na * b  = 85\na / b  = 3.4\na // b = 3\na % b  = 2\na ** 2 = 289"
},
{
"id": "p4",
"l": "py",
"lv": 1,
"t": "Input – Add Two Numbers",
"d": "Read numbers from the user with input().",
"py": "a = int(input(\"Enter first number: \"))\nb = int(input(\"Enter second number: \"))\nprint(\"Sum =\", a + b)",
"out": "Enter first number: 25\nEnter second number: 17\nSum = 42",
"in": "25\n17\n"
},
{
"id": "p5",
"l": "py",
"lv": 1,
"t": "Area of Rectangle",
"d": "Area and perimeter from length and width.",
"py": "length = float(input(\"Length: \"))\nwidth = float(input(\"Width: \"))\nprint(\"Area      =\", length * width)\nprint(\"Perimeter =\", 2 * (length + width))",
"out": "Length: 12\nWidth: 7.5\nArea      = 90.0\nPerimeter = 39.0",
"in": "12\n7.5\n"
},
{
"id": "p6",
"l": "py",
"lv": 1,
"t": "Simple Interest",
"d": "SI = P × R × T / 100",
"py": "p = float(input(\"Principal: \"))\nr = float(input(\"Rate (%): \"))\nt = float(input(\"Time (years): \"))\nsi = p * r * t / 100\nprint(\"Simple Interest =\", si)\nprint(\"Total Amount    =\", p + si)",
"out": "Principal: 10000\nRate (%): 8\nTime (years): 3\nSimple Interest = 2400.0\nTotal Amount    = 12400.0",
"in": "10000\n8\n3\n"
},
{
"id": "p7",
"l": "py",
"lv": 1,
"t": "Celsius to Fahrenheit",
"d": "F = C × 9/5 + 32",
"py": "c = float(input(\"Temperature in Celsius: \"))\nf = c * 9 / 5 + 32\nprint(c, \"°C =\", f, \"°F\")",
"out": "Temperature in Celsius: 37\n37.0 °C = 98.6 °F",
"in": "37\n"
},
{
"id": "p8",
"l": "py",
"lv": 1,
"t": "Swap Two Numbers",
"d": "Swap with a temporary variable and the Python way.",
"py": "a, b = 10, 20\nprint(\"Before:\", a, b)\ntemp = a\na = b\nb = temp\nprint(\"After (temp):\", a, b)\na, b = b, a\nprint(\"After (Python way):\", a, b)",
"out": "Before: 10 20\nAfter (temp): 20 10\nAfter (Python way): 10 20"
},
{
"id": "p9",
"l": "py",
"lv": 1,
"t": "Even or Odd",
"d": "Use the % operator with if-else.",
"py": "n = int(input(\"Enter a number: \"))\nif n % 2 == 0:\n    print(n, \"is Even\")\nelse:\n    print(n, \"is Odd\")",
"out": "Enter a number: 27\n27 is Odd",
"in": "27\n"
},
{
"id": "p10",
"l": "py",
"lv": 1,
"t": "Largest of Three Numbers",
"d": "if-elif-else and max().",
"py": "a = int(input(\"a: \"))\nb = int(input(\"b: \"))\nc = int(input(\"c: \"))\nif a >= b and a >= c:\n    largest = a\nelif b >= c:\n    largest = b\nelse:\n    largest = c\nprint(\"Largest =\", largest)\nprint(\"Using max():\", max(a, b, c))",
"out": "a: 45\nb: 92\nc: 38\nLargest = 92\nUsing max(): 92",
"in": "45\n92\n38\n"
},
{
"id": "p11",
"l": "py",
"lv": 1,
"t": "Grade from Marks",
"d": "if-elif ladder.",
"py": "marks = int(input(\"Enter marks (0-100): \"))\nif marks >= 75:\n    grade = \"A – Distinction\"\nelif marks >= 60:\n    grade = \"B – First Class\"\nelif marks >= 50:\n    grade = \"C – Second Class\"\nelif marks >= 40:\n    grade = \"D – Pass\"\nelse:\n    grade = \"F – Fail\"\nprint(\"Grade:\", grade)",
"out": "Enter marks (0-100): 68\nGrade: B – First Class",
"in": "68\n"
},
{
"id": "p12",
"l": "py",
"lv": 1,
"t": "Leap Year",
"d": "Check if a year is a leap year.",
"py": "year = int(input(\"Enter year: \"))\nif (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:\n    print(year, \"is a Leap Year\")\nelse:\n    print(year, \"is not a Leap Year\")",
"out": "Enter year: 2028\n2028 is a Leap Year",
"in": "2028\n"
},
{
"id": "p13",
"l": "py",
"lv": 1,
"t": "Multiplication Table (for loop)",
"d": "Print the table of a number.",
"py": "n = int(input(\"Table of: \"))\nfor i in range(1, 11):\n    print(n, \"x\", i, \"=\", n * i)",
"out": "Table of: 7\n7 x 1 = 7\n7 x 2 = 14\n7 x 3 = 21\n7 x 4 = 28\n7 x 5 = 35\n7 x 6 = 42\n7 x 7 = 49\n7 x 8 = 56\n7 x 9 = 63\n7 x 10 = 70",
"in": "7\n"
},
{
"id": "p14",
"l": "py",
"lv": 1,
"t": "Sum of N Natural Numbers (while)",
"d": "1 + 2 + … + n using a while loop.",
"py": "n = int(input(\"Enter n: \"))\ntotal = 0\ni = 1\nwhile i <= n:\n    total += i\n    i += 1\nprint(\"Sum of first\", n, \"numbers =\", total)\nprint(\"Formula n(n+1)/2 =\", n * (n + 1) // 2)",
"out": "Enter n: 100\nSum of first 100 numbers = 5050\nFormula n(n+1)/2 = 5050",
"in": "100\n"
},
{
"id": "p15",
"l": "py",
"lv": 1,
"t": "Factorial",
"d": "n! using a loop.",
"py": "n = int(input(\"Enter a number: \"))\nfact = 1\nfor i in range(1, n + 1):\n    fact *= i\nprint(n, \"! =\", fact, sep=\"\")",
"out": "Enter a number: 6\n6! =720",
"in": "6\n"
},
{
"id": "p16",
"l": "py",
"lv": 1,
"t": "Fibonacci Series",
"d": "Print the first n terms.",
"py": "n = int(input(\"How many terms? \"))\na, b = 0, 1\nfor _ in range(n):\n    print(a, end=\" \")\n    a, b = b, a + b\nprint()",
"out": "How many terms? 12\n0 1 1 2 3 5 8 13 21 34 55 89 ",
"in": "12\n"
},
{
"id": "p17",
"l": "py",
"lv": 1,
"t": "Prime Number Check",
"d": "A prime has exactly two factors.",
"py": "n = int(input(\"Enter a number: \"))\nis_prime = n > 1\nfor i in range(2, int(n ** 0.5) + 1):\n    if n % i == 0:\n        is_prime = False\n        break\nprint(n, \"is Prime\" if is_prime else \"is not Prime\")",
"out": "Enter a number: 97\n97 is Prime",
"in": "97\n"
},
{
"id": "p18",
"l": "py",
"lv": 1,
"t": "Reverse a Number",
"d": "Reverse the digits using // and %.",
"py": "n = int(input(\"Enter a number: \"))\nrev = 0\nwhile n > 0:\n    rev = rev * 10 + n % 10\n    n //= 10\nprint(\"Reversed =\", rev)",
"out": "Enter a number: 12345\nReversed = 54321",
"in": "12345\n"
},
{
"id": "p19",
"l": "py",
"lv": 1,
"t": "Palindrome String",
"d": "Reads the same forwards and backwards.",
"py": "word = input(\"Enter a word: \")\nif word.lower() == word.lower()[::-1]:\n    print(word, \"is a Palindrome\")\nelse:\n    print(word, \"is not a Palindrome\")",
"out": "Enter a word: Madam\nMadam is a Palindrome",
"in": "Madam\n"
},
{
"id": "p20",
"l": "py",
"lv": 1,
"t": "Sum of Digits",
"d": "Add all digits of a number.",
"py": "n = input(\"Enter a number: \")\ntotal = 0\nfor d in n:\n    total += int(d)\nprint(\"Sum of digits =\", total)",
"out": "Enter a number: 45872\nSum of digits = 26",
"in": "45872\n"
},
{
"id": "p21",
"l": "py",
"lv": 2,
"t": "String Methods",
"d": "upper, lower, title, replace, split, find, count.",
"py": "s = \"computer operator and programming assistant\"\nprint(s.upper())\nprint(s.title())\nprint(s.replace(\"operator\", \"OPERATOR\"))\nprint(s.split())\nprint(\"Length:\", len(s))\nprint(\"Find 'and':\", s.find(\"and\"))\nprint(\"Count 'o':\", s.count(\"o\"))\nprint(s[0:8], \"|\", s[-9:])",
"out": "COMPUTER OPERATOR AND PROGRAMMING ASSISTANT\nComputer Operator And Programming Assistant\ncomputer OPERATOR and programming assistant\n['computer', 'operator', 'and', 'programming', 'assistant']\nLength: 43\nFind 'and': 18\nCount 'o': 4\ncomputer | assistant"
},
{
"id": "p22",
"l": "py",
"lv": 2,
"t": "Count Vowels and Consonants",
"d": "Loop through each letter.",
"py": "text = input(\"Enter a sentence: \")\nvowels = consonants = 0\nfor ch in text.lower():\n    if ch in \"aeiou\":\n        vowels += 1\n    elif ch.isalpha():\n        consonants += 1\nprint(\"Vowels    :\", vowels)\nprint(\"Consonants:\", consonants)",
"out": "Enter a sentence: Industrial Training Institute\nVowels    : 11\nConsonants: 16",
"in": "Industrial Training Institute\n"
},
{
"id": "p23",
"l": "py",
"lv": 2,
"t": "List Operations",
"d": "append, insert, remove, sort, slicing.",
"py": "marks = [78, 92, 65, 88]\nmarks.append(71)\nmarks.insert(0, 99)\nprint(marks)\nmarks.remove(65)\nmarks.sort()\nprint(\"Sorted :\", marks)\nprint(\"Reverse:\", marks[::-1])\nprint(\"Max:\", max(marks), \"Min:\", min(marks), \"Sum:\", sum(marks))\nprint(\"First two:\", marks[:2])",
"out": "[99, 78, 92, 65, 88, 71]\nSorted : [71, 78, 88, 92, 99]\nReverse: [99, 92, 88, 78, 71]\nMax: 99 Min: 71 Sum: 428\nFirst two: [71, 78]"
},
{
"id": "p24",
"l": "py",
"lv": 2,
"t": "List Comprehension",
"d": "Create lists in one line.",
"py": "squares = [n * n for n in range(1, 11)]\nevens = [n for n in range(1, 21) if n % 2 == 0]\nnames = [\"amit\", \"neha\", \"ravi\"]\ncaps = [n.capitalize() for n in names]\nprint(squares)\nprint(evens)\nprint(caps)",
"out": "[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]\n[2, 4, 6, 8, 10, 12, 14, 16, 18, 20]\n['Amit', 'Neha', 'Ravi']"
},
{
"id": "p25",
"l": "py",
"lv": 2,
"t": "Tuples",
"d": "Ordered, unchangeable collections.",
"py": "student = (\"Pooja\", 21, \"COPA\")\nprint(student)\nprint(\"Name :\", student[0])\nname, age, trade = student          # unpacking\nprint(name, \"-\", trade)\nprint(\"Length:\", len(student))\nprint(\"Index of 'COPA':\", student.index(\"COPA\"))\nmonths = (\"Jan\", \"Feb\", \"Mar\") * 2\nprint(months)",
"out": "('Pooja', 21, 'COPA')\nName : Pooja\nPooja - COPA\nLength: 3\nIndex of 'COPA': 2\n('Jan', 'Feb', 'Mar', 'Jan', 'Feb', 'Mar')"
},
{
"id": "p26",
"l": "py",
"lv": 2,
"t": "Set Operations",
"d": "Union, intersection, difference.",
"py": "copa = {\"Amit\", \"Neha\", \"Ravi\", \"Kiran\"}\npython_club = {\"Neha\", \"Kiran\", \"Sagar\"}\nprint(\"Union       :\", sorted(copa | python_club))\nprint(\"Intersection:\", sorted(copa & python_club))\nprint(\"Only COPA   :\", sorted(copa - python_club))\ncopa.add(\"Pooja\")\nprint(\"After add   :\", sorted(copa))",
"out": "Union       : ['Amit', 'Kiran', 'Neha', 'Ravi', 'Sagar']\nIntersection: ['Kiran', 'Neha']\nOnly COPA   : ['Amit', 'Ravi']\nAfter add   : ['Amit', 'Kiran', 'Neha', 'Pooja', 'Ravi']"
},
{
"id": "p27",
"l": "py",
"lv": 2,
"t": "Dictionary – Student Marks",
"d": "key: value pairs, loop and update.",
"py": "marks = {\"Theory\": 78, \"Practical\": 92, \"Employability\": 85}\nmarks[\"Workshop\"] = 70               # add\nmarks[\"Theory\"] = 80                 # update\nfor subject, m in marks.items():\n    print(f\"{subject:<14}: {m}\")\nprint(\"Total:\", sum(marks.values()))\nprint(\"Best subject:\", max(marks, key=marks.get))",
"out": "Theory        : 80\nPractical     : 92\nEmployability : 85\nWorkshop      : 70\nTotal: 327\nBest subject: Practical"
},
{
"id": "p28",
"l": "py",
"lv": 2,
"t": "Functions with Default Arguments",
"d": "Parameters with default values and keyword arguments.",
"py": "def greet(name, msg=\"Good morning\"):\n    print(msg + \",\", name + \"!\")\n\ndef power(base, exp=2):\n    return base ** exp\n\ngreet(\"Amit\")\ngreet(\"Neha\", \"Good evening\")\nprint(power(5))\nprint(power(2, 10))\nprint(power(exp=3, base=4))",
"out": "Good morning, Amit!\nGood evening, Neha!\n25\n1024\n64"
},
{
"id": "p29",
"l": "py",
"lv": 2,
"t": "Recursion",
"d": "A function that calls itself – factorial and power.",
"py": "def factorial(n):\n    if n <= 1:\n        return 1\n    return n * factorial(n - 1)\n\ndef power(a, b):\n    return 1 if b == 0 else a * power(a, b - 1)\n\nprint(\"5! =\", factorial(5))\nprint(\"10! =\", factorial(10))\nprint(\"2^8 =\", power(2, 8))",
"out": "5! = 120\n10! = 3628800\n2^8 = 256"
},
{
"id": "p30",
"l": "py",
"lv": 2,
"t": "Lambda, map and filter",
"d": "Small anonymous functions.",
"py": "nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]\nsquare = lambda x: x * x\nprint(square(9))\nprint(list(map(lambda x: x * 10, nums)))\nprint(list(filter(lambda x: x % 3 == 0, nums)))\nnames = [\"Ravi\", \"amit\", \"Neha\"]\nprint(sorted(names, key=lambda s: s.lower()))",
"out": "81\n[10, 20, 30, 40, 50, 60, 70, 80, 90, 100]\n[3, 6, 9]\n['amit', 'Neha', 'Ravi']"
},
{
"id": "p31",
"l": "py",
"lv": 2,
"t": "Star Pyramid Pattern",
"d": "Nested loops to print a pyramid.",
"py": "rows = int(input(\"Rows: \"))\nfor i in range(1, rows + 1):\n    print(\" \" * (rows - i) + \"* \" * i)",
"out": "Rows: 5\n    * \n   * * \n  * * * \n * * * * \n* * * * * ",
"in": "5\n"
},
{
"id": "p32",
"l": "py",
"lv": 2,
"t": "Number Patterns",
"d": "Triangle of numbers and Floyd's triangle.",
"py": "n = 5\nfor i in range(1, n + 1):\n    for j in range(1, i + 1):\n        print(j, end=\" \")\n    print()\nprint(\"Floyd's triangle:\")\nk = 1\nfor i in range(1, n + 1):\n    print(\" \".join(str(k + j) for j in range(i)))\n    k += i",
"out": "1 \n1 2 \n1 2 3 \n1 2 3 4 \n1 2 3 4 5 \nFloyd's triangle:\n1\n2 3\n4 5 6\n7 8 9 10\n11 12 13 14 15"
},
{
"id": "p33",
"l": "py",
"lv": 2,
"t": "Armstrong Numbers",
"d": "153 = 1³ + 5³ + 3³",
"py": "def is_armstrong(n):\n    digits = str(n)\n    return n == sum(int(d) ** len(digits) for d in digits)\n\nprint(\"Armstrong numbers from 1 to 1000:\")\nprint([n for n in range(1, 1001) if is_armstrong(n)])",
"out": "Armstrong numbers from 1 to 1000:\n[1, 2, 3, 4, 5, 6, 7, 8, 9, 153, 370, 371, 407]"
},
{
"id": "p34",
"l": "py",
"lv": 2,
"t": "GCD and LCM",
"d": "Greatest common divisor and least common multiple.",
"py": "import math\na = int(input(\"a: \"))\nb = int(input(\"b: \"))\n\nx, y = a, b\nwhile y:\n    x, y = y, x % y\nprint(\"GCD (loop) =\", x)\nprint(\"GCD (math) =\", math.gcd(a, b))\nprint(\"LCM        =\", a * b // x)",
"out": "a: 24\nb: 36\nGCD (loop) = 12\nGCD (math) = 12\nLCM        = 72",
"in": "24\n36\n"
},
{
"id": "p35",
"l": "py",
"lv": 2,
"t": "Bubble Sort",
"d": "Sort a list by swapping neighbours.",
"py": "data = [64, 34, 25, 12, 22, 11, 90]\nprint(\"Before:\", data)\nn = len(data)\nfor i in range(n - 1):\n    for j in range(n - 1 - i):\n        if data[j] > data[j + 1]:\n            data[j], data[j + 1] = data[j + 1], data[j]\nprint(\"After :\", data)",
"out": "Before: [64, 34, 25, 12, 22, 11, 90]\nAfter : [11, 12, 22, 25, 34, 64, 90]"
},
{
"id": "p36",
"l": "py",
"lv": 2,
"t": "Linear and Binary Search",
"d": "Find an item in a list.",
"py": "def linear(lst, x):\n    for i, v in enumerate(lst):\n        if v == x:\n            return i\n    return -1\n\ndef binary(lst, x):\n    low, high = 0, len(lst) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if lst[mid] == x:\n            return mid\n        if lst[mid] < x:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return -1\n\nnums = [3, 8, 15, 21, 34, 47, 59, 72]\nprint(\"Linear search 34 → index\", linear(nums, 34))\nprint(\"Binary search 59 → index\", binary(nums, 59))\nprint(\"Binary search 10 → index\", binary(nums, 10))",
"out": "Linear search 34 → index 4\nBinary search 59 → index 6\nBinary search 10 → index -1"
},
{
"id": "p37",
"l": "py",
"lv": 2,
"t": "Matrix Addition and Multiplication",
"d": "Nested lists as matrices.",
"py": "A = [[1, 2], [3, 4]]\nB = [[5, 6], [7, 8]]\nadd = [[A[i][j] + B[i][j] for j in range(2)] for i in range(2)]\nmul = [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]\nprint(\"A + B:\")\nfor row in add:\n    print(row)\nprint(\"A x B:\")\nfor row in mul:\n    print(row)",
"out": "A + B:\n[6, 8]\n[10, 12]\nA x B:\n[19, 22]\n[43, 50]"
},
{
"id": "p38",
"l": "py",
"lv": 2,
"t": "Exception Handling",
"d": "try, except, else and finally.",
"py": "values = [\"10\", \"0\", \"abc\"]\nfor v in values:\n    try:\n        n = int(v)\n        result = 100 / n\n    except ValueError:\n        print(v, \"→ Error: not a number\")\n    except ZeroDivisionError:\n        print(v, \"→ Error: cannot divide by zero\")\n    else:\n        print(v, \"→ 100 /\", n, \"=\", result)\n    finally:\n        print(\"   checked\", v)",
"out": "10 → 100 / 10 = 10.0\n   checked 10\n0 → Error: cannot divide by zero\n   checked 0\nabc → Error: not a number\n   checked abc"
},
{
"id": "p39",
"l": "py",
"lv": 3,
"t": "File Handling – Write and Read",
"d": "Create a text file, write lines and read them back.",
"py": "with open(\"students.txt\", \"w\") as f:\n    f.write(\"Amit,78\\n\")\n    f.write(\"Neha,92\\n\")\n    f.write(\"Ravi,65\\n\")\n\nwith open(\"students.txt\", \"a\") as f:\n    f.write(\"Pooja,88\\n\")\n\nwith open(\"students.txt\") as f:\n    for line in f:\n        name, marks = line.strip().split(\",\")\n        print(f\"{name:<6} {marks}\")",
"out": "Amit   78\nNeha   92\nRavi   65\nPooja  88"
},
{
"id": "p40",
"l": "py",
"lv": 3,
"t": "Class and Object",
"d": "A Student class with methods.",
"py": "class Student:\n    def __init__(self, name, marks):\n        self.name = name\n        self.marks = marks\n\n    def percentage(self):\n        return sum(self.marks) / len(self.marks)\n\n    def show(self):\n        print(f\"{self.name}: {self.percentage():.2f}%\")\n\ns1 = Student(\"Amit\", [78, 85, 90])\ns2 = Student(\"Neha\", [92, 88, 95])\ns1.show()\ns2.show()",
"out": "Amit: 84.33%\nNeha: 91.67%"
},
{
"id": "p41",
"l": "py",
"lv": 3,
"t": "Inheritance",
"d": "A child class reuses the parent class.",
"py": "class Person:\n    def __init__(self, name):\n        self.name = name\n\n    def intro(self):\n        return \"I am \" + self.name\n\nclass Trainee(Person):\n    def __init__(self, name, trade):\n        super().__init__(name)\n        self.trade = trade\n\n    def intro(self):                      # method overriding\n        return super().intro() + \", trainee of \" + self.trade\n\nprint(Person(\"Mr. Patil\").intro())\nprint(Trainee(\"Kiran\", \"COPA\").intro())",
"out": "I am Mr. Patil\nI am Kiran, trainee of COPA"
},
{
"id": "p42",
"l": "py",
"lv": 3,
"t": "Bank Account (Encapsulation)",
"d": "Deposit, withdraw and a private balance.",
"py": "class BankAccount:\n    def __init__(self, owner, balance=0):\n        self.owner = owner\n        self.__balance = balance          # private\n\n    def deposit(self, amount):\n        self.__balance += amount\n        print(f\"Deposited {amount}. Balance: {self.__balance}\")\n\n    def withdraw(self, amount):\n        if amount > self.__balance:\n            print(\"Insufficient balance!\")\n        else:\n            self.__balance -= amount\n            print(f\"Withdrew {amount}. Balance: {self.__balance}\")\n\nacc = BankAccount(\"Sagar\", 1000)\nacc.deposit(500)\nacc.withdraw(300)\nacc.withdraw(5000)",
"out": "Deposited 500. Balance: 1500\nWithdrew 300. Balance: 1200\nInsufficient balance!"
},
{
"id": "p43",
"l": "py",
"lv": 3,
"t": "math and statistics Modules",
"d": "Use built-in modules.",
"py": "import math\nimport statistics as st\n\nprint(\"sqrt(144) =\", math.sqrt(144))\nprint(\"pi        =\", round(math.pi, 4))\nprint(\"ceil(4.2) =\", math.ceil(4.2), \" floor(4.8) =\", math.floor(4.8))\nprint(\"10!       =\", math.factorial(10))\nmarks = [78, 85, 92, 65, 85, 70]\nprint(\"Mean   :\", round(st.mean(marks), 2))\nprint(\"Median :\", st.median(marks))\nprint(\"Mode   :\", st.mode(marks))",
"out": "sqrt(144) = 12.0\npi        = 3.1416\nceil(4.2) = 5  floor(4.8) = 4\n10!       = 3628800\nMean   : 79.17\nMedian : 81.5\nMode   : 85"
},
{
"id": "p44",
"l": "py",
"lv": 3,
"t": "Formatted Report with f-strings",
"d": "Neat columns using format specifiers.",
"py": "items = [(\"Notebook\", 3, 45.0), (\"Pen\", 10, 10.0), (\"Calculator\", 1, 499.5)]\nprint(f\"{'Item':<12}{'Qty':>5}{'Rate':>10}{'Amount':>10}\")\nprint(\"-\" * 37)\ntotal = 0\nfor name, qty, rate in items:\n    amount = qty * rate\n    total += amount\n    print(f\"{name:<12}{qty:>5}{rate:>10.2f}{amount:>10.2f}\")\nprint(\"-\" * 37)\nprint(f\"{'Total':<27}{total:>10.2f}\")",
"out": "Item          Qty      Rate    Amount\n-------------------------------------\nNotebook        3     45.00    135.00\nPen            10     10.00    100.00\nCalculator      1    499.50    499.50\n-------------------------------------\nTotal                          734.50"
},
{
"id": "p45",
"l": "py",
"lv": 3,
"t": "Word Frequency (collections.Counter)",
"d": "Count how many times each word appears.",
"py": "from collections import Counter\n\ntext = \"\"\"python is easy python is powerful\nlearn python at iti and practise python daily\"\"\"\nwords = text.split()\ncount = Counter(words)\nprint(\"Total words:\", len(words))\nfor word, n in count.most_common(4):\n    print(f\"{word:<10} {n}\")",
"out": "Total words: 14\npython     4\nis         2\neasy       1\npowerful   1"
},
{
"id": "p46",
"l": "py",
"lv": 3,
"t": "Regular Expressions – Validate Input",
"d": "Check e-mail and mobile numbers with re.",
"py": "import re\n\nemails = [\"amit@gmail.com\", \"neha.iti@yahoo.in\", \"wrong@\", \"test@site\"]\nmobiles = [\"9876543210\", \"12345\", \"8888888888\"]\nemail_re = r\"^[\\w.]+@[\\w]+\\.[a-z]{2,}$\"\nfor e in emails:\n    print(f\"{e:<20}\", \"valid\" if re.match(email_re, e) else \"invalid\")\nfor m in mobiles:\n    print(f\"{m:<20}\", \"valid\" if re.fullmatch(r\"[6-9]\\d{9}\", m) else \"invalid\")",
"out": "amit@gmail.com       valid\nneha.iti@yahoo.in    valid\nwrong@               invalid\ntest@site            invalid\n9876543210           valid\n12345                invalid\n8888888888           valid"
},
{
"id": "p47",
"l": "py",
"lv": 3,
"t": "JSON Data",
"d": "Convert Python data to JSON text and back.",
"py": "import json\n\nstudent = {\"name\": \"Kiran\", \"trade\": \"COPA\", \"marks\": [78, 85, 90], \"passed\": True}\ntext = json.dumps(student)\nprint(\"JSON:\", text)\ndata = json.loads(text)\nprint(\"Name from JSON:\", data[\"name\"])\nprint(json.dumps(student, indent=2))",
"out": "JSON: {\"name\": \"Kiran\", \"trade\": \"COPA\", \"marks\": [78, 85, 90], \"passed\": true}\nName from JSON: Kiran\n{\n  \"name\": \"Kiran\",\n  \"trade\": \"COPA\",\n  \"marks\": [\n    78,\n    85,\n    90\n  ],\n  \"passed\": true\n}"
},
{
"id": "p48",
"l": "py",
"lv": 3,
"t": "Generators and yield",
"d": "Produce values one at a time.",
"py": "def countdown(n):\n    while n > 0:\n        yield n\n        n -= 1\n\ndef even_numbers(limit):\n    for i in range(0, limit + 1, 2):\n        yield i\n\nfor x in countdown(5):\n    print(x, end=\" \")\nprint(\"Go!\")\nprint(list(even_numbers(20)))\nsquares = (x * x for x in range(6))     # generator expression\nprint(sum(squares))",
"out": "5 4 3 2 1 Go!\n[0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20]\n55"
},
{
"id": "p49",
"l": "py",
"lv": 3,
"t": "Decorators",
"d": "Add extra work to a function without changing it.",
"py": "def log(func):\n    def wrapper(*args):\n        print(\"Calling\", func.__name__, \"with\", args)\n        result = func(*args)\n        print(\"Result:\", result)\n        return result\n    return wrapper\n\n@log\ndef add(a, b):\n    return a + b\n\n@log\ndef area(r):\n    return round(3.1416 * r * r, 2)\n\nadd(5, 7)\narea(3)",
"out": "Calling add with (5, 7)\nResult: 12\nCalling area with (3,)\nResult: 28.27"
},
{
"id": "p50",
"l": "py",
"lv": 3,
"t": "Mini Project – Student Result System",
"d": "Read students, calculate results and print a merit list.",
"py": "def grade(p):\n    return \"A\" if p >= 75 else \"B\" if p >= 60 else \"C\" if p >= 50 else \"D\" if p >= 40 else \"F\"\n\nn = int(input(\"Number of students: \"))\nstudents = []\nfor i in range(n):\n    name = input(f\"Name of student {i + 1}: \")\n    marks = [int(x) for x in input(\"Marks of 3 subjects (space separated): \").split()]\n    total = sum(marks)\n    per = total / len(marks)\n    result = \"PASS\" if min(marks) >= 40 else \"FAIL\"\n    students.append((name, total, per, grade(per), result))\n\nstudents.sort(key=lambda s: s[1], reverse=True)\nprint()\nprint(f\"{'Rank':<5}{'Name':<10}{'Total':>6}{'%':>8}{'Grade':>7}{'Result':>8}\")\nprint(\"-\" * 44)\nfor rank, (name, total, per, g, res) in enumerate(students, 1):\n    print(f\"{rank:<5}{name:<10}{total:>6}{per:>8.2f}{g:>7}{res:>8}\")\nprint(\"-\" * 44)\nprint(\"Class topper:\", students[0][0])",
"out": "Number of students: 3\nName of student 1: Amit\nMarks of 3 subjects (space separated): 78 85 90\nName of student 2: Neha\nMarks of 3 subjects (space separated): 92 88 95\nName of student 3: Ravi\nMarks of 3 subjects (space separated): 35 60 52\n\nRank Name       Total       %  Grade  Result\n--------------------------------------------\n1    Neha         275   91.67      A    PASS\n2    Amit         253   84.33      A    PASS\n3    Ravi         147   49.00      D    FAIL\n--------------------------------------------\nClass topper: Neha",
"in": "3\nAmit\n78 85 90\nNeha\n92 88 95\nRavi\n35 60 52\n"
}
];

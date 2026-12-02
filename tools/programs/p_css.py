# CSS – 50 programs, basic → advanced.  (level, title, description, html, css, js)
B, I, A = 1, 2, 3
P = [
(B, "Three Ways to Add CSS", "Inline style, internal <style> and an external file (style.css).", """<style>
  .internal { color: green; }
</style>
<p style="color: red;">1. Inline CSS (style attribute)</p>
<p class="internal">2. Internal CSS (style tag)</p>
<p class="external">3. External CSS (style.css file)</p>""", """.external { color: blue; font-weight: bold; }""", ""),
(B, "CSS Selectors", "Element, class, id, group and universal selectors.", """<h2>Element selector</h2>
<p class="note">Class selector</p>
<p id="special">ID selector</p>
<h3>Group selector</h3><h4>Group selector</h4>""", """* { font-family: Arial, sans-serif; }   /* universal */
h2 { color: #1554e0; }                       /* element */
.note { background: #fff3cd; padding: 6px; } /* class   */
#special { color: #fff; background: #e5383b; padding: 6px; } /* id */
h3, h4 { color: #18a957; }                   /* group   */""", ""),
(B, "Colours in CSS", "Colour names, HEX, RGB, RGBA and HSL.", """<p class="c1">Colour name: tomato</p>
<p class="c2">HEX: #1554e0</p>
<p class="c3">RGB: rgb(24, 169, 87)</p>
<p class="c4">RGBA: semi-transparent</p>
<p class="c5">HSL: hsl(280, 70%, 50%)</p>""", """p { padding: 8px; color: #fff; }
.c1 { background: tomato; }
.c2 { background: #1554e0; }
.c3 { background: rgb(24, 169, 87); }
.c4 { background: rgba(0, 0, 0, 0.5); }
.c5 { background: hsl(280, 70%, 50%); }""", ""),
(B, "Backgrounds and Gradients", "Background colour, image, linear and radial gradients.", """<div class="b1">Solid colour</div>
<div class="b2">Linear gradient</div>
<div class="b3">Radial gradient</div>
<div class="b4">Background image</div>""", """div { height: 70px; margin: 8px 0; color: #fff; font: bold 18px Arial; display: flex; align-items: center; justify-content: center; border-radius: 10px; }
.b1 { background-color: #0b1f4d; }
.b2 { background: linear-gradient(90deg, #1554e0, #7b3fe4); }
.b3 { background: radial-gradient(circle, #ffc21a, #e5383b); }
.b4 { background: url("https://picsum.photos/600/100") center / cover; }""", ""),
(B, "Font Properties", "font-family, size, weight, style and line-height.", """<p class="f1">Arial, 20px, bold</p>
<p class="f2">Georgia, italic</p>
<p class="f3">Courier New – monospace for code</p>
<p class="f4">Line height 2 – more space between lines. More space between lines. More space between lines.</p>""", """.f1 { font-family: Arial; font-size: 20px; font-weight: bold; }
.f2 { font-family: Georgia, serif; font-style: italic; font-size: 18px; }
.f3 { font-family: "Courier New", monospace; }
.f4 { line-height: 2; width: 260px; }""", ""),
(B, "Text Properties", "Alignment, decoration, transform, spacing and indent.", """<p class="t1">Centre aligned</p>
<p class="t2">Underlined and overlined</p>
<p class="t3">uppercase text</p>
<p class="t4">Letter spacing</p>
<p class="t5">Text indent – the first line moves to the right. This is a long paragraph to show the indent.</p>""", """.t1 { text-align: center; }
.t2 { text-decoration: underline overline; }
.t3 { text-transform: uppercase; }
.t4 { letter-spacing: 6px; word-spacing: 10px; }
.t5 { text-indent: 40px; width: 300px; }""", ""),
(B, "Border Styles", "Solid, dashed, dotted, double and more.", """<p class="b1">solid</p><p class="b2">dashed</p><p class="b3">dotted</p>
<p class="b4">double</p><p class="b5">groove</p><p class="b6">different sides</p>""", """p { padding: 8px; width: 200px; }
.b1 { border: 3px solid #1554e0; }
.b2 { border: 3px dashed #e5383b; }
.b3 { border: 3px dotted #18a957; }
.b4 { border: 6px double #7b3fe4; }
.b5 { border: 6px groove #ffc21a; }
.b6 { border-top: 4px solid red; border-right: 4px dashed blue; border-bottom: 4px dotted green; border-left: 4px double orange; }""", ""),
(B, "Rounded Corners and Shapes", "border-radius makes rounded boxes, circles and pills.", """<div class="box r1">8px</div>
<div class="box r2">Circle</div>
<div class="box r3">Pill button</div>
<div class="box r4">Leaf</div>""", """.box { display: inline-flex; align-items: center; justify-content: center; margin: 8px; background: #1554e0; color: #fff; width: 100px; height: 100px; }
.r1 { border-radius: 8px; }
.r2 { border-radius: 50%; }
.r3 { border-radius: 50px; width: 160px; height: 50px; }
.r4 { border-radius: 0 50%; }""", ""),
(B, "Box Model – Margin and Padding", "Content + padding + border + margin.", """<div class="box">Content</div>
<p>Blue = padding, black line = border, space outside = margin.</p>""", """.box {
  width: 150px;
  padding: 20px;          /* inside space  */
  border: 5px solid #000; /* the line      */
  margin: 30px;           /* outside space */
  background: #cfe0ff;
  background-clip: content-box;
  box-shadow: 0 0 0 20px #8fb3ff inset;
}""", ""),
(B, "Width, Height and box-sizing", "content-box vs border-box.", """<div class="a">content-box (default)</div>
<div class="b">border-box</div>
<p>Both have width 200px and padding 20px – which one is wider?</p>""", """div { width: 200px; padding: 20px; border: 4px solid #1554e0; margin: 10px 0; background: #e6eeff; }
.a { box-sizing: content-box; }
.b { box-sizing: border-box; }""", ""),
(B, "display: block, inline, inline-block", "How elements sit next to each other.", """<h4>block</h4><span class="blk">A</span><span class="blk">B</span>
<h4>inline</h4><div class="inl">A</div><div class="inl">B</div>
<h4>inline-block</h4><div class="ib">A</div><div class="ib">B</div>
<h4>none</h4><div style="display:none">Hidden</div><p>(nothing is shown)</p>""", """.blk { display: block; background: #ffd6d6; margin: 4px; }
.inl { display: inline; background: #d6ffe0; padding: 10px; }
.ib  { display: inline-block; background: #d6e4ff; width: 80px; height: 50px; margin: 4px; }""", ""),
(B, "Styling Lists", "Custom bullets, numbers and list position.", """<ul class="u"><li>Keyboard</li><li>Mouse</li><li>Scanner</li></ul>
<ol class="o"><li>Start</li><li>Process</li><li>End</li></ol>
<ul class="none"><li>No bullets</li><li>Menu item</li></ul>""", """.u { list-style-type: square; color: #1554e0; }
.o { list-style-type: upper-roman; list-style-position: inside; background: #f3f6fc; }
.none { list-style: none; padding: 0; }
.none li { background: #0b1f4d; color: #fff; margin: 4px 0; padding: 6px 10px; border-radius: 6px; width: 140px; }""", ""),
(B, "Styling Links (:hover, :visited)", "Different colours for link states.", """<p><a href="#">Normal link</a></p>
<p><a href="#" class="btn">Link as a button</a></p>""", """a:link { color: #1554e0; }
a:visited { color: #7b3fe4; }
a:hover { color: #e5383b; text-decoration: none; }
a:active { color: orange; }
.btn { display: inline-block; padding: 10px 18px; background: #18a957; color: #fff; border-radius: 8px; text-decoration: none; }
.btn:hover { background: #0e7a3e; color: #fff; }""", ""),
(B, "Styling Tables (Zebra Stripes)", "Borders, padding, header colour and striped rows.", """<table>
  <tr><th>Name</th><th>Trade</th><th>Marks</th></tr>
  <tr><td>Amit</td><td>COPA</td><td>85</td></tr>
  <tr><td>Neha</td><td>COPA</td><td>92</td></tr>
  <tr><td>Ravi</td><td>Fitter</td><td>74</td></tr>
  <tr><td>Pooja</td><td>COPA</td><td>88</td></tr>
</table>""", """table { border-collapse: collapse; width: 100%; font-family: Arial; }
th, td { padding: 10px; border-bottom: 1px solid #ddd; text-align: left; }
th { background: #0b1f4d; color: #fff; }
tr:nth-child(even) { background: #f3f6fc; }
tr:hover { background: #ffeaa7; }""", ""),
(B, "Styling Form Elements", "Nice inputs, focus effect and buttons.", """<form>
  <input type="text" placeholder="Your name">
  <input type="email" placeholder="Your e-mail">
  <select><option>COPA</option><option>Electrician</option></select>
  <button type="button">Submit</button>
</form>""", """input, select { display: block; width: 260px; padding: 10px; margin: 8px 0; border: 2px solid #ccd6eb; border-radius: 8px; font-size: 15px; }
input:focus, select:focus { outline: none; border-color: #1554e0; box-shadow: 0 0 0 4px rgba(21, 84, 224, .15); }
button { width: 282px; padding: 11px; background: #1554e0; color: #fff; border: 0; border-radius: 8px; font-size: 16px; cursor: pointer; }
button:hover { background: #0b3fae; }""", ""),
(B, "Box Shadow and Text Shadow", "Add depth to boxes and text.", """<div class="card">Box shadow</div>
<h1 class="glow">Text Shadow</h1>""", """.card { width: 200px; padding: 30px; background: #fff; border-radius: 12px; box-shadow: 0 10px 25px rgba(0, 0, 0, .2); text-align: center; }
.glow { font-size: 42px; color: #1554e0; text-shadow: 3px 3px 0 #ffc21a, 6px 6px 10px rgba(0, 0, 0, .3); }""", ""),
(B, "Opacity and Transparency", "opacity vs rgba background.", """<div class="wrap">
  <div class="o1">opacity: 1</div>
  <div class="o2">opacity: 0.6</div>
  <div class="o3">opacity: 0.3</div>
  <div class="o4">rgba background (text stays solid)</div>
</div>""", """.wrap { background: url("https://picsum.photos/500/200") center / cover; padding: 10px; }
.wrap div { padding: 10px; margin: 6px; background: #1554e0; color: #fff; font-weight: bold; }
.o2 { opacity: .6; } .o3 { opacity: .3; }
.o4 { background: rgba(21, 84, 224, .4) !important; }""", ""),
(B, "Overflow", "What happens when content is bigger than its box.", """<div class="box visible">visible: text goes outside the box when it is too long for this small box.</div>
<div class="box hidden">hidden: extra text is cut off when it is too long for this small box.</div>
<div class="box scroll">scroll: scroll bars appear when the text is too long for this small box.</div>""", """.box { width: 200px; height: 50px; border: 2px solid #1554e0; margin: 0 0 40px; }
.hidden { overflow: hidden; } .scroll { overflow: auto; }""", ""),
(B, "Position: relative and absolute", "Place an element exactly where you want.", """<div class="parent">
  Parent (relative)
  <div class="badge">NEW</div>
  <div class="moved">relative: moved 20px</div>
</div>""", """.parent { position: relative; width: 280px; height: 150px; background: #e6eeff; padding: 10px; }
.badge { position: absolute; top: -10px; right: -10px; background: #e5383b; color: #fff; padding: 4px 10px; border-radius: 20px; }
.moved { position: relative; left: 20px; top: 20px; background: #ffc21a; width: 160px; }""", ""),
(B, "Fixed and Sticky Header", "Headers that stay on screen while scrolling.", """<header>Sticky header – scroll down</header>
<div class="content">Scroll the output ↓</div>
<div class="fab">Fixed</div>""", """header { position: sticky; top: 0; background: #0b1f4d; color: #fff; padding: 12px; }
.content { height: 900px; padding: 10px; background: linear-gradient(#fff, #cfe0ff); }
.fab { position: fixed; right: 16px; bottom: 16px; background: #e5383b; color: #fff; padding: 14px; border-radius: 50%; }""", ""),
(I, "Float – Two Column Layout", "The old way to make columns.", """<div class="left">Left column (float: left)</div>
<div class="right">Right column (float: right)</div>
<div class="clear">Footer (clear: both)</div>""", """.left { float: left; width: 60%; background: #e6eeff; height: 120px; }
.right { float: right; width: 38%; background: #fff3cd; height: 120px; }
.clear { clear: both; background: #0b1f4d; color: #fff; padding: 8px; }""", ""),
(I, "Flexbox Basics", "justify-content and align-items in a flex container.", """<div class="flex"><div>1</div><div>2</div><div>3</div></div>""", """.flex {
  display: flex;
  justify-content: space-between;   /* horizontal */
  align-items: center;              /* vertical   */
  height: 150px;
  background: #f3f6fc;
  padding: 10px;
}
.flex div { width: 70px; height: 70px; background: #1554e0; color: #fff; display: flex; align-items: center; justify-content: center; font-size: 24px; border-radius: 10px; }""", ""),
(I, "Centre Anything with Flexbox", "The easiest way to centre a box.", """<div class="page"><div class="box">I am in the centre</div></div>""", """.page { display: flex; justify-content: center; align-items: center; height: 250px; background: #0b1f4d; }
.box { background: #ffc21a; padding: 24px; border-radius: 12px; font-weight: bold; }""", ""),
(I, "Navigation Bar with Flexbox", "Logo on the left, menu on the right.", """<nav class="nav">
  <div class="logo">COPA</div>
  <ul><li><a href="#">Home</a></li><li><a href="#">Courses</a></li><li><a href="#">Contact</a></li></ul>
</nav>""", """.nav { display: flex; justify-content: space-between; align-items: center; background: #0b1f4d; padding: 12px 20px; }
.logo { color: #ffc21a; font: bold 22px Arial; }
.nav ul { display: flex; gap: 18px; list-style: none; margin: 0; padding: 0; }
.nav a { color: #fff; text-decoration: none; }
.nav a:hover { color: #ffc21a; }""", ""),
(I, "Wrapping Cards with Flexbox", "Cards that move to the next line on small screens.", """<div class="cards">
  <div class="card">HTML</div><div class="card">CSS</div><div class="card">JS</div>
  <div class="card">Python</div><div class="card">SQL</div><div class="card">Excel</div>
</div>""", """.cards { display: flex; flex-wrap: wrap; gap: 12px; }
.card { flex: 1 1 140px; padding: 30px 10px; text-align: center; background: linear-gradient(135deg, #1554e0, #7b3fe4); color: #fff; border-radius: 12px; font-weight: bold; }""", ""),
(I, "CSS Grid Basics", "Rows and columns with grid.", """<div class="grid"><div>1</div><div>2</div><div>3</div><div>4</div><div>5</div><div>6</div></div>""", """.grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);   /* 3 equal columns */
  gap: 10px;
}
.grid div { background: #18a957; color: #fff; padding: 20px; text-align: center; font-size: 22px; border-radius: 8px; }""", ""),
(I, "Grid Template Areas Layout", "A full page layout with named areas.", """<div class="layout">
  <header>Header</header><nav>Menu</nav><main>Main content</main><aside>Ads</aside><footer>Footer</footer>
</div>""", """.layout {
  display: grid;
  grid-template-areas: "head head head" "nav main side" "foot foot foot";
  grid-template-columns: 120px 1fr 100px;
  gap: 8px; min-height: 260px;
}
header { grid-area: head; } nav { grid-area: nav; } main { grid-area: main; } aside { grid-area: side; } footer { grid-area: foot; }
.layout > * { background: #e6eeff; padding: 10px; border-radius: 6px; }""", ""),
(I, "Image Gallery with Grid", "A responsive photo gallery.", """<div class="gallery">
  <img src="https://picsum.photos/id/10/300/200" alt=""><img src="https://picsum.photos/id/20/300/200" alt="">
  <img src="https://picsum.photos/id/30/300/200" alt=""><img src="https://picsum.photos/id/40/300/200" alt="">
  <img src="https://picsum.photos/id/50/300/200" alt=""><img src="https://picsum.photos/id/60/300/200" alt="">
</div>""", """.gallery { display: grid; grid-template-columns: repeat(auto-fill, minmax(140px, 1fr)); gap: 8px; }
.gallery img { width: 100%; height: 110px; object-fit: cover; border-radius: 8px; transition: transform .3s; }
.gallery img:hover { transform: scale(1.05); }""", ""),
(I, "Pseudo-elements ::before and ::after", "Add content with CSS only.", """<h2 class="title">Important</h2>
<p class="quote">Practice makes a man perfect</p>
<ul class="tick"><li>HTML</li><li>CSS</li></ul>""", """.title::before { content: "★ "; color: #ffc21a; }
.title::after { content: " ★"; color: #ffc21a; }
.quote::before { content: "“"; font-size: 30px; color: #1554e0; }
.quote::after { content: "”"; font-size: 30px; color: #1554e0; }
.tick { list-style: none; } .tick li::before { content: "✔ "; color: #18a957; }""", ""),
(I, "nth-child Selectors", "Style odd, even and every 3rd item.", """<ul>
  <li>Item 1</li><li>Item 2</li><li>Item 3</li><li>Item 4</li><li>Item 5</li><li>Item 6</li>
</ul>""", """li { padding: 6px; list-style: none; }
li:nth-child(odd) { background: #f3f6fc; }
li:nth-child(3n) { color: #e5383b; font-weight: bold; }
li:first-child { border-top: 3px solid #1554e0; }
li:last-child { border-bottom: 3px solid #1554e0; }""", ""),
(I, "Hover Effects on Buttons", "Colour, lift and outline effects on hover.", """<button class="b1">Colour</button>
<button class="b2">Lift</button>
<button class="b3">Outline</button>""", """button { padding: 12px 22px; margin: 6px; border: 2px solid #1554e0; border-radius: 8px; font-size: 16px; cursor: pointer; transition: all .3s; }
.b1 { background: #1554e0; color: #fff; } .b1:hover { background: #e5383b; border-color: #e5383b; }
.b2 { background: #18a957; color: #fff; border-color: #18a957; } .b2:hover { transform: translateY(-5px); box-shadow: 0 8px 16px rgba(0, 0, 0, .25); }
.b3 { background: transparent; color: #1554e0; } .b3:hover { background: #1554e0; color: #fff; }""", ""),
(I, "Transitions", "Smooth change from one style to another.", """<div class="box">Hover me</div>""", """.box {
  width: 120px; height: 120px; background: #1554e0; color: #fff;
  display: flex; align-items: center; justify-content: center; border-radius: 10px;
  transition: width 1s, background 1s, border-radius 1s;
}
.box:hover { width: 280px; background: #e5383b; border-radius: 60px; }""", ""),
(I, "Transform – rotate, scale, skew, translate", "Change the shape and position of elements.", """<div class="t r">rotate</div><div class="t s">scale</div><div class="t k">skew</div><div class="t m">translate</div>""", """.t { display: inline-flex; width: 90px; height: 90px; margin: 20px; align-items: center; justify-content: center; background: #7b3fe4; color: #fff; }
.r { transform: rotate(20deg); }
.s { transform: scale(1.2); }
.k { transform: skew(15deg, 5deg); }
.m { transform: translate(20px, 20px); }""", ""),
(I, "Gradient Buttons", "Beautiful buttons using gradients.", """<button class="g1">Download</button>
<button class="g2">Subscribe</button>
<button class="g3">Register</button>""", """button { border: 0; color: #fff; padding: 14px 26px; margin: 6px; border-radius: 40px; font: bold 16px Arial; cursor: pointer; box-shadow: 0 8px 16px rgba(0, 0, 0, .2); }
.g1 { background: linear-gradient(135deg, #1554e0, #00c6ff); }
.g2 { background: linear-gradient(135deg, #e5383b, #ff8a00); }
.g3 { background: linear-gradient(135deg, #18a957, #a8e063); }""", ""),
(I, "CSS Variables (Custom Properties)", "Change a colour in one place – everywhere updates.", """<div class="card"><h2>Title</h2><p>Text</p><button>Button</button></div>""", """:root { --main: #e5383b; --radius: 14px; }   /* change --main and see */
.card { border: 3px solid var(--main); border-radius: var(--radius); padding: 16px; width: 220px; }
.card h2 { color: var(--main); }
.card button { background: var(--main); color: #fff; border: 0; padding: 8px 16px; border-radius: var(--radius); }""", ""),
(I, "Media Queries – Responsive Design", "Different layout on mobile and desktop.", """<div class="row"><div>Box 1</div><div>Box 2</div><div>Box 3</div></div>
<p>Make the output panel narrow – the boxes stack.</p>""", """.row { display: flex; gap: 10px; }
.row div { flex: 1; padding: 20px; background: #1554e0; color: #fff; text-align: center; }
@media (max-width: 500px) {
  .row { flex-direction: column; }
  .row div { background: #e5383b; }
}""", ""),
(I, "Dropdown Menu (CSS only)", "A menu that opens on hover.", """<nav><ul class="menu">
  <li><a href="#">Home</a></li>
  <li><a href="#">Courses ▾</a>
    <ul class="sub"><li><a href="#">COPA</a></li><li><a href="#">Electrician</a></li><li><a href="#">Fitter</a></li></ul>
  </li>
  <li><a href="#">Contact</a></li>
</ul></nav>""", """.menu { list-style: none; margin: 0; padding: 0; display: flex; background: #0b1f4d; }
.menu > li { position: relative; }
.menu a { display: block; padding: 12px 18px; color: #fff; text-decoration: none; }
.menu a:hover { background: #1554e0; }
.sub { display: none; position: absolute; top: 100%; left: 0; list-style: none; padding: 0; background: #10296a; min-width: 150px; }
.menu li:hover .sub { display: block; }""", ""),
(I, "Tooltip (CSS only)", "A small hint box that appears on hover.", """<p>Hover over <span class="tip" data-tip="Central Processing Unit">CPU</span> and <span class="tip" data-tip="Random Access Memory">RAM</span>.</p>""", """.tip { position: relative; border-bottom: 2px dotted #1554e0; cursor: help; }
.tip::after {
  content: attr(data-tip); position: absolute; bottom: 130%; left: 50%; transform: translateX(-50%);
  background: #0b1f4d; color: #fff; padding: 6px 10px; border-radius: 6px; white-space: nowrap; font-size: 13px;
  opacity: 0; pointer-events: none; transition: opacity .3s;
}
.tip:hover::after { opacity: 1; }
p { margin-top: 50px; }""", ""),
(A, "Keyframe Animation – Bouncing Ball", "@keyframes moves the ball up and down.", """<div class="ball"></div>""", """.ball { width: 60px; height: 60px; border-radius: 50%; background: radial-gradient(circle at 30% 30%, #ffd76a, #e5383b); margin: 20px auto; animation: bounce 1s infinite alternate ease-in; }
@keyframes bounce {
  from { transform: translateY(0); }
  to   { transform: translateY(150px); }
}""", ""),
(A, "Loading Spinner", "A rotating loader made with borders.", """<div class="spinner"></div><p>Loading…</p>""", """.spinner { width: 60px; height: 60px; border: 6px solid #e6eeff; border-top-color: #1554e0; border-radius: 50%; animation: spin 1s linear infinite; margin: 20px auto; }
@keyframes spin { to { transform: rotate(360deg); } }
p { text-align: center; font-family: Arial; }""", ""),
(A, "Animated Progress Bars", "Skill bars that fill up.", """<p>HTML</p><div class="bar"><span style="--w:90%"></span></div>
<p>CSS</p><div class="bar"><span style="--w:75%"></span></div>
<p>JavaScript</p><div class="bar"><span style="--w:60%"></span></div>""", """.bar { height: 16px; background: #e6eeff; border-radius: 10px; overflow: hidden; }
.bar span { display: block; height: 100%; width: var(--w); background: linear-gradient(90deg, #18a957, #1554e0); border-radius: 10px; animation: fill 2s ease-out; }
@keyframes fill { from { width: 0; } }
p { margin: 10px 0 4px; font-family: Arial; }""", ""),
(A, "3D Card Flip", "Hover to flip the card and see the back.", """<div class="scene"><div class="card">
  <div class="face front">HTML</div>
  <div class="face back">HyperText Markup Language</div>
</div></div>""", """.scene { width: 220px; height: 140px; perspective: 800px; margin: 20px; }
.card { width: 100%; height: 100%; position: relative; transform-style: preserve-3d; transition: transform .8s; }
.scene:hover .card { transform: rotateY(180deg); }
.face { position: absolute; inset: 0; backface-visibility: hidden; display: flex; align-items: center; justify-content: center; border-radius: 12px; color: #fff; font: bold 18px Arial; text-align: center; padding: 10px; }
.front { background: #e44d26; }
.back { background: #1554e0; transform: rotateY(180deg); }""", ""),
(A, "Pricing Table", "Three plans with a highlighted middle plan.", """<div class="plans">
  <div class="plan"><h3>Basic</h3><p class="price">₹199</p><p>10 tests</p><button>Choose</button></div>
  <div class="plan best"><h3>Standard</h3><p class="price">₹499</p><p>50 tests</p><button>Choose</button></div>
  <div class="plan"><h3>Premium</h3><p class="price">₹999</p><p>Unlimited</p><button>Choose</button></div>
</div>""", """.plans { display: flex; gap: 14px; justify-content: center; flex-wrap: wrap; font-family: Arial; }
.plan { width: 160px; padding: 20px; text-align: center; border: 2px solid #e3e8f2; border-radius: 14px; }
.best { border-color: #1554e0; transform: scale(1.08); box-shadow: 0 10px 25px rgba(21, 84, 224, .25); }
.price { font-size: 28px; font-weight: bold; color: #1554e0; }
.plan button { background: #1554e0; color: #fff; border: 0; padding: 8px 18px; border-radius: 20px; }""", ""),
(A, "Glassmorphism Card", "Frosted-glass effect with backdrop-filter.", """<div class="bg"><div class="glass"><h2>Glass Card</h2><p>backdrop-filter: blur()</p></div></div>""", """.bg { height: 260px; display: flex; align-items: center; justify-content: center; background: linear-gradient(135deg, #7b3fe4, #e5383b, #ffc21a); }
.glass { padding: 24px 32px; color: #fff; border-radius: 16px; background: rgba(255, 255, 255, .18); border: 1px solid rgba(255, 255, 255, .4); backdrop-filter: blur(10px); box-shadow: 0 8px 30px rgba(0, 0, 0, .2); font-family: Arial; }""", ""),
(A, "Dark Mode Toggle (CSS only)", "A checkbox switches the page to dark mode.", """<input type="checkbox" id="dark">
<div class="page">
  <label for="dark" class="switch">🌙 Dark mode</label>
  <h2>Hello!</h2><p>Click the button to change the theme.</p>
</div>""", """#dark { display: none; }
.page { padding: 20px; background: #fff; color: #222; transition: all .4s; font-family: Arial; }
.switch { cursor: pointer; padding: 8px 14px; border-radius: 20px; background: #0b1f4d; color: #fff; }
#dark:checked + .page { background: #121826; color: #f1f1f1; }
#dark:checked + .page .switch { background: #ffc21a; color: #000; }""", ""),
(A, "Tabs (CSS only)", "Click a tab to show its content – using radio buttons.", """<div class="tabs">
  <input type="radio" name="t" id="t1" checked><label for="t1">HTML</label>
  <input type="radio" name="t" id="t2"><label for="t2">CSS</label>
  <input type="radio" name="t" id="t3"><label for="t3">JS</label>
  <div class="c c1">HTML gives structure.</div>
  <div class="c c2">CSS gives design.</div>
  <div class="c c3">JS gives actions.</div>
</div>""", """.tabs input { display: none; }
.tabs label { display: inline-block; padding: 10px 18px; background: #e6eeff; cursor: pointer; border-radius: 8px 8px 0 0; }
.c { display: none; padding: 16px; border: 2px solid #1554e0; }
#t1:checked ~ .c1, #t2:checked ~ .c2, #t3:checked ~ .c3 { display: block; }
#t1:checked + label, #t2:checked + label, #t3:checked + label { background: #1554e0; color: #fff; }""", ""),
(A, "Styled Accordion", "Beautiful FAQ using details and summary.", """<details><summary>What is CSS?</summary><p>Cascading Style Sheets – used to design web pages.</p></details>
<details><summary>What is Flexbox?</summary><p>A one-dimensional layout system.</p></details>
<details><summary>What is Grid?</summary><p>A two-dimensional layout system.</p></details>""", """details { border: 1px solid #ccd6eb; border-radius: 10px; margin: 8px 0; overflow: hidden; font-family: Arial; }
summary { padding: 12px 16px; background: #f3f6fc; cursor: pointer; font-weight: bold; list-style: none; }
summary::after { content: "+"; float: right; }
details[open] summary { background: #1554e0; color: #fff; }
details[open] summary::after { content: "−"; }
details p { padding: 0 16px; }""", ""),
(A, "Vertical Timeline", "Events on a line with dots.", """<div class="timeline">
  <div class="ev"><b>2024</b><p>Passed SSC</p></div>
  <div class="ev"><b>2025</b><p>Joined ITI COPA</p></div>
  <div class="ev"><b>2026</b><p>Got NTC certificate</p></div>
  <div class="ev"><b>2027</b><p>First job!</p></div>
</div>""", """.timeline { border-left: 4px solid #1554e0; margin-left: 20px; padding-left: 20px; font-family: Arial; }
.ev { position: relative; margin-bottom: 18px; background: #f3f6fc; padding: 10px; border-radius: 8px; }
.ev::before { content: ""; position: absolute; left: -31px; top: 12px; width: 14px; height: 14px; border-radius: 50%; background: #ffc21a; border: 3px solid #1554e0; }
.ev p { margin: 4px 0 0; }""", ""),
(A, "Responsive Landing Hero", "A full-width hero section that works on every screen.", """<section class="hero">
  <div class="text"><h1>Learn Coding at ITI</h1><p>HTML, CSS, JavaScript and Python – from zero to projects.</p><a href="#">Start Free</a></div>
  <img src="https://picsum.photos/id/0/400/300" alt="Laptop">
</section>""", """.hero { display: flex; align-items: center; gap: 24px; padding: 30px; background: linear-gradient(135deg, #0b1f4d, #1554e0); color: #fff; font-family: Arial; border-radius: 16px; }
.text { flex: 1; } .hero h1 { font-size: clamp(24px, 5vw, 40px); margin: 0 0 10px; }
.hero a { display: inline-block; margin-top: 10px; background: #ffc21a; color: #000; padding: 10px 22px; border-radius: 30px; text-decoration: none; font-weight: bold; }
.hero img { width: 40%; border-radius: 12px; }
@media (max-width: 600px) { .hero { flex-direction: column; text-align: center; } .hero img { width: 100%; } }""", ""),
(A, "Complete Portfolio Page", "A personal portfolio – the final CSS project.", """<header><h1>Sneha Patil</h1><p>Web Designer · ITI COPA</p></header>
<section class="skills"><span>HTML</span><span>CSS</span><span>JavaScript</span><span>Python</span></section>
<section class="projects">
  <div class="p"><h3>College Website</h3><p>HTML + CSS</p></div>
  <div class="p"><h3>Calculator</h3><p>JavaScript</p></div>
  <div class="p"><h3>Result System</h3><p>Python</p></div>
</section>
<footer>Contact: sneha@example.com</footer>""", """:root { --c: #7b3fe4; }
body { margin: 0; font-family: Arial; background: #f7f5ff; }
header { text-align: center; padding: 40px 10px; background: linear-gradient(135deg, var(--c), #1554e0); color: #fff; }
header h1 { margin: 0; font-size: 36px; }
.skills { display: flex; justify-content: center; gap: 10px; flex-wrap: wrap; padding: 16px; }
.skills span { background: #fff; border: 2px solid var(--c); color: var(--c); padding: 6px 14px; border-radius: 20px; font-weight: bold; }
.projects { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 14px; padding: 10px 20px; }
.p { background: #fff; padding: 16px; border-radius: 14px; box-shadow: 0 6px 16px rgba(0, 0, 0, .08); transition: transform .3s; }
.p:hover { transform: translateY(-6px); }
footer { text-align: center; padding: 16px; color: #666; }""", ""),
]

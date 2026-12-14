# Web Design – HTML practicals 36 to 53
P = [
("Create an Image Gallery", "To display multiple images in a gallery using CSS Grid.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Image Gallery</title>

    <style>
        body {
            font-family: Arial;
            text-align: center;
        }

        .gallery {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 15px;
            padding: 20px;
        }

        .gallery img {
            width: 100%;
            height: 180px;
            object-fit: cover;
            border-radius: 10px;
        }

        @media(max-width:600px) {
            .gallery {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>

    <h1>My Image Gallery</h1>

    <div class="gallery">
        <img src="image1.jpg" alt="Image 1">
        <img src="image2.jpg" alt="Image 2">
        <img src="image3.jpg" alt="Image 3">
        <img src="image4.jpg" alt="Image 4">
        <img src="image5.jpg" alt="Image 5">
        <img src="image6.jpg" alt="Image 6">
    </div>

</body>
</html>''')], "image1.jpg ते image6.jpg या Images HTML फाईलच्या त्याच Folder मध्ये ठेवा.", ""),
("Header, Footer and Main Tags", "To demonstrate HTML5 semantic layout elements.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Semantic HTML</title>
</head>
<body>

    <header style="background:navy;color:white;padding:20px;">
        <h1>My Website</h1>
        <p>Learning HTML5</p>
    </header>

    <main style="padding:20px;">

        <h2>About HTML</h2>

        <p>HTML stands for HyperText Markup Language.</p>

        <section>
            <h2>HTML Features</h2>
            <ul>
                <li>Easy to Learn</li>
                <li>Browser Support</li>
                <li>Multimedia Support</li>
            </ul>
        </section>

    </main>

    <footer style="background:gray;
                   color:white;
                   text-align:center;
                   padding:15px;">

        <p>Copyright 2026 My Website</p>

    </footer>

</body>
</html>''')], "", ""),
("Section and Article Tags", "To demonstrate SECTION and ARTICLE tags.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Section and Article</title>
</head>
<body>

    <header>
        <h1>Technology News</h1>
    </header>

    <main>

        <section>
            <h2>Computer Technology</h2>

            <article>
                <h3>What is HTML?</h3>
                <p>HTML is used to create webpages.</p>
            </article>

            <article>
                <h3>What is CSS?</h3>
                <p>CSS is used to style webpages.</p>
            </article>

        </section>

        <section>
            <h2>Programming Languages</h2>

            <article>
                <h3>Python</h3>
                <p>Python is a popular programming language.</p>
            </article>

        </section>

    </main>

    <footer>
        <p>Technology Learning Website</p>
    </footer>

</body>
</html>''')], "", ""),
("Create a Webpage using iframe", "To display another webpage inside the current webpage.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Iframe Example</title>
</head>
<body>

    <h1>HTML Iframe Example</h1>

    <p>Google Website:</p>

    <iframe
        src="https://www.wikipedia.org"
        width="700"
        height="400"
        title="Wikipedia Website">
    </iframe>

</body>
</html>''')], "काही Websites सुरक्षा कारणांमुळे iframe मध्ये उघडण्यास परवानगी देत नाहीत.", ""),
("Embed YouTube Video", "To embed a YouTube video using iframe.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>YouTube Video</title>
</head>
<body>

    <h1>HTML Tutorial</h1>

    <iframe
        width="560"
        height="315"
        src="https://www.youtube.com/embed/UB1O30fR-EE"
        title="HTML Tutorial Video"
        allowfullscreen>
    </iframe>

</body>
</html>''')], "हा उदाहरणासाठी वापरलेला Video ID आहे. स्वतःच्या पसंतीचा YouTube Video ID वापरू शकता.", ""),
("Create a Resume using HTML", "To design a simple professional resume.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>My Resume</title>

    <style>
        body {
            font-family: Arial;
            background: #eeeeee;
        }

        .resume {
            background: white;
            width: 700px;
            max-width: 90%;
            margin: 20px auto;
            padding: 25px;
        }

        h1 {
            color: navy;
        }

        h2 {
            color: #003366;
            border-bottom: 2px solid #003366;
        }

        @media print {
            body {
                background: white;
            }
        }
    </style>
</head>
<body>

    <div class="resume">

        <h1>Rahul Patil</h1>

        <p>Email: rahul@example.com</p>
        <p>Mobile: 9876543210</p>
        <p>Address: Panvel, Maharashtra</p>

        <h2>Career Objective</h2>
        <p>To work in a reputed organization and
        improve my technical skills.</p>

        <h2>Educational Qualification</h2>

        <table border="1" cellpadding="8" width="100%">
            <tr>
                <th>Qualification</th>
                <th>Year</th>
                <th>Percentage</th>
            </tr>

            <tr>
                <td>SSC</td>
                <td>2022</td>
                <td>75%</td>
            </tr>

            <tr>
                <td>ITI COPA</td>
                <td>2024</td>
                <td>85%</td>
            </tr>
        </table>

        <h2>Technical Skills</h2>
        <ul>
            <li>HTML</li>
            <li>CSS</li>
            <li>JavaScript</li>
            <li>MS Office</li>
        </ul>

        <h2>Personal Details</h2>
        <p>Date of Birth: 01-01-2005</p>
        <p>Nationality: Indian</p>

        <h2>Declaration</h2>
        <p>I hereby declare that all the
        information provided is true.</p>

        <br>
        <button onclick="window.print()">
            Print Resume
        </button>

    </div>

</body>
</html>''')], "", ""),
("Personal Profile Webpage", "To create a personal profile webpage.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>My Profile</title>

    <style>
        body {
            font-family: Arial;
            background: #eaf2ff;
            text-align: center;
        }

        .profile {
            background: white;
            width: 350px;
            max-width: 90%;
            margin: 50px auto;
            padding: 25px;
            border-radius: 15px;
            box-shadow: 0 0 10px gray;
        }

        img {
            width: 120px;
            height: 120px;
            border-radius: 50%;
            object-fit: cover;
        }

        h1 {
            color: navy;
        }
    </style>
</head>
<body>

    <div class="profile">

        <img src="profile.jpg" alt="Profile Photo">

        <h1>Rahul Patil</h1>

        <h3>Computer Student</h3>

        <p>I am learning HTML, CSS and JavaScript.</p>

        <h3>My Skills</h3>

        <p>HTML | CSS | JavaScript | Python</p>

        <h3>Contact</h3>

        <p>rahul@example.com</p>

        <a href="https://www.linkedin.com">
            LinkedIn Profile
        </a>

    </div>

</body>
</html>''')], "profile.jpg ही Image HTML फाईलच्या त्याच Folder मध्ये ठेवा.", ""),
("Product Information Webpage", "To create a product information webpage.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Product Information</title>

    <style>
        body {
            font-family: Arial;
            background: #f4f4f4;
        }

        .product {
            background: white;
            width: 350px;
            max-width: 90%;
            margin: 40px auto;
            padding: 20px;
            text-align: center;
            border-radius: 10px;
        }

        img {
            width: 100%;
            height: 200px;
            object-fit: contain;
        }

        .price {
            color: green;
            font-size: 24px;
            font-weight: bold;
        }

        button {
            background: orange;
            border: none;
            padding: 12px 25px;
            cursor: pointer;
        }
    </style>
</head>
<body>

    <div class="product">

        <img src="laptop.jpg" alt="Laptop">

        <h2>HP Laptop</h2>

        <p>Intel Core i5 Processor</p>

        <p>8GB RAM | 512GB SSD</p>

        <p class="price">₹45,000</p>

        <button onclick="alert('Product Selected')">
            Buy Now
        </button>

    </div>

</body>
</html>''')], "laptop.jpg ही Image HTML फाईलच्या त्याच Folder मध्ये ठेवा.", ""),
("Computer Course Information Webpage", "To display computer courses and their details.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Computer Courses</title>

    <style>
        body {
            font-family: Arial;
            background: #eef3f8;
            margin: 0;
        }

        header {
            background: navy;
            color: white;
            text-align: center;
            padding: 20px;
        }

        .courses {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 20px;
            padding: 25px;
        }

        .card {
            background: white;
            width: 220px;
            padding: 20px;
            border-radius: 10px;
            text-align: center;
        }

        button {
            background: orange;
            padding: 10px;
            border: none;
        }
    </style>
</head>
<body>

    <header>
        <h1>Computer Training Institute</h1>
        <p>Learn Today, Lead Tomorrow</p>
    </header>

    <h2 style="text-align:center;">
        Our Courses
    </h2>

    <div class="courses">

        <div class="card">
            <h2>HTML</h2>
            <p>Learn Website Development.</p>
            <p>Duration: 1 Month</p>
            <button>View Course</button>
        </div>

        <div class="card">
            <h2>CSS</h2>
            <p>Learn Website Designing.</p>
            <p>Duration: 1 Month</p>
            <button>View Course</button>
        </div>

        <div class="card">
            <h2>Python</h2>
            <p>Learn Programming.</p>
            <p>Duration: 2 Months</p>
            <button>View Course</button>
        </div>

    </div>

</body>
</html>''')], "", ""),
("College Contact Us Webpage", "To design a Contact Us webpage with contact details and form.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Contact Us</title>

    <style>
        body {
            font-family: Arial;
            background: #edf2f7;
            margin: 0;
        }

        header {
            background: navy;
            color: white;
            text-align: center;
            padding: 20px;
        }

        .container {
            background: white;
            max-width: 600px;
            margin: 30px auto;
            padding: 25px;
            border-radius: 10px;
        }

        input, textarea {
            width: 100%;
            padding: 10px;
            margin: 8px 0;
            box-sizing: border-box;
        }

        button {
            background: orange;
            padding: 12px 25px;
            border: none;
            cursor: pointer;
        }
    </style>
</head>
<body>

    <header>
        <h1>Contact Us</h1>
        <p>Government College</p>
    </header>

    <div class="container">

        <h2>Our Contact Details</h2>

        <p>Address: Panvel, Maharashtra</p>
        <p>Email: info@college.com</p>
        <p>Phone: 9876543210</p>

        <hr>

        <h2>Send Your Message</h2>

        <form onsubmit="alert('Thank you for your message!'); return false;">

            <label>Your Name:</label>
            <input type="text"
                   placeholder="Enter your name"
                   required>

            <label>Your Email:</label>
            <input type="email"
                   placeholder="Enter your email"
                   required>

            <label>Subject:</label>
            <input type="text"
                   placeholder="Enter subject"
                   required>

            <label>Message:</label>
            <textarea rows="5"
                      placeholder="Write your message"
                      required></textarea>

            <button type="submit">
                Send Message
            </button>

        </form>

    </div>

</body>
</html>''')], "", ""),
("Create a Responsive Webpage using HTML5 and CSS3", "To create a responsive webpage that works on desktop, tablet and mobile devices.", [("index.html", r'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport"
          content="width=device-width, initial-scale=1.0">

    <title>Responsive Website</title>

    <style>
        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            font-family: Arial;
        }

        header {
            background: navy;
            color: white;
            text-align: center;
            padding: 25px;
        }

        nav {
            background: #333;
            padding: 15px;
            text-align: center;
        }

        nav a {
            color: white;
            text-decoration: none;
            padding: 15px;
        }

        .container {
            display: flex;
            padding: 20px;
            gap: 20px;
        }

        .box {
            background: lightblue;
            padding: 30px;
            flex: 1;
            text-align: center;
        }

        footer {
            background: navy;
            color: white;
            text-align: center;
            padding: 15px;
        }

        @media(max-width:600px) {
            .container {
                flex-direction: column;
            }

            nav a {
                display: block;
                padding: 10px;
            }
        }
    </style>
</head>
<body>

    <header>
        <h1>My Responsive Website</h1>
        <p>Learn Web Development</p>
    </header>

    <nav>
        <a href="#home">Home</a>
        <a href="#about">About</a>
        <a href="#courses">Courses</a>
    </nav>

    <div class="container" id="home">
        <div class="box">
            <h2>HTML</h2>
            <p>Structure of Website</p>
        </div>

        <div class="box">
            <h2>CSS</h2>
            <p>Design of Website</p>
        </div>

        <div class="box">
            <h2>JavaScript</h2>
            <p>Website Functionality</p>
        </div>
    </div>

    <footer>
        <p>Copyright 2026 My Website</p>
    </footer>

</body>
</html>''')], "", ""),
("Create a Personal Portfolio Website", "To create a personal portfolio website displaying personal information, skills and projects.", [("index.html", r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>My Portfolio</title>

<style>
body {
    margin: 0;
    font-family: Arial;
    background: #f1f5f9;
}

header {
    background: #14213d;
    color: white;
    text-align: center;
    padding: 40px;
}

section {
    background: white;
    margin: 20px auto;
    padding: 25px;
    max-width: 800px;
    border-radius: 10px;
}

h2 {
    color: #0077b6;
}

.project {
    background: #e0f2fe;
    padding: 15px;
    margin: 10px 0;
}
</style>
</head>

<body>

<header>
    <h1>Rahul Patil</h1>
    <h3>Web Developer</h3>
    <p>Welcome to My Portfolio</p>
</header>

<section>
    <h2>About Me</h2>
    <p>I am a COPA student learning
    HTML, CSS and JavaScript.</p>
</section>

<section>
    <h2>My Skills</h2>
    <ul>
        <li>HTML</li>
        <li>CSS</li>
        <li>JavaScript</li>
        <li>Python</li>
    </ul>
</section>

<section>
    <h2>My Projects</h2>

    <div class="project">
        <h3>Student Registration Form</h3>
        <p>Created using HTML and CSS.</p>
    </div>

    <div class="project">
        <h3>College Website</h3>
        <p>Created using HTML, CSS and JavaScript.</p>
    </div>
</section>

<section>
    <h2>Contact Me</h2>
    <p>Email: rahul@example.com</p>
    <p>Mobile: 9876543210</p>
</section>

</body>
</html>''')], "", ""),
("Complete College Website with Multiple Pages", "To create a multi-page college website.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>College Home</title>
</head>
<body>

<header>
    <h1>ABC College</h1>
    <p>Welcome to ABC College</p>
</header>

<nav>
    <a href="index.html">Home</a> |
    <a href="about.html">About</a> |
    <a href="contact.html">Contact</a>
</nav>

<hr>

<h2>Home Page</h2>
<p>Welcome to our college website.</p>

<h3>Our Courses</h3>
<ul>
    <li>Computer Science</li>
    <li>Information Technology</li>
    <li>Mechanical</li>
</ul>

</body>
</html>'''), ("about.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>About College</title>
</head>
<body>

<h1>About Our College</h1>

<nav>
    <a href="index.html">Home</a> |
    <a href="about.html">About</a> |
    <a href="contact.html">Contact</a>
</nav>

<hr>

<p>ABC College provides quality education.</p>

<p>Our aim is to develop technical skills
among students.</p>

</body>
</html>'''), ("contact.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Contact College</title>
</head>
<body>

<h1>Contact Us</h1>

<nav>
    <a href="index.html">Home</a> |
    <a href="about.html">About</a> |
    <a href="contact.html">Contact</a>
</nav>

<hr>

<p>Address: Panvel, Maharashtra</p>
<p>Email: info@abccollege.com</p>
<p>Phone: 9876543210</p>

</body>
</html>''')], "एकाच Folder मध्ये तीन Files तयार करा: index.html, about.html आणि contact.html. Output मधील Home / About / Contact links वर click करून पाने बदलून पहा.", ""),
("Create a Website using External CSS", "To apply external CSS to an HTML document.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>External CSS</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <h1>Welcome to My Website</h1>

    <p>This webpage uses External CSS.</p>

    <button>Click Here</button>

</body>
</html>'''), ("style.css", r'''body {
    background-color: lightblue;
    font-family: Arial;
    text-align: center;
}

h1 {
    color: navy;
    margin-top: 100px;
}

p {
    font-size: 22px;
    color: darkblue;
}

button {
    background-color: orange;
    padding: 12px 25px;
    border: none;
    cursor: pointer;
}''')], "दोन Files तयार करा: index.html आणि style.css (दोन्ही एकाच Folder मध्ये).", ""),
("Internal and Inline CSS", "To demonstrate Inline CSS and Internal CSS.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>CSS Types</title>

    <style>
        h2 {
            color: blue;
            text-align: center;
        }

        p {
            font-size: 20px;
            color: green;
        }
    </style>
</head>
<body>

    <h1 style="color:red;text-align:center;">
        Inline CSS Example
    </h1>

    <h2>Internal CSS Example</h2>

    <p>This paragraph uses Internal CSS.</p>

</body>
</html>''')], "", ""),
("Create a Responsive Navigation Bar", "To create a navigation bar with a mobile menu.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Responsive Navigation</title>

<style>
body {
    margin: 0;
    font-family: Arial;
}

nav {
    background: #123456;
    padding: 15px;
}

nav a {
    color: white;
    text-decoration: none;
    padding: 15px;
    display: inline-block;
}

nav a:hover {
    background: orange;
    color: black;
}

#menu {
    display: none;
    color: white;
    font-size: 25px;
    cursor: pointer;
}

@media(max-width:600px) {
    #menu {
        display: block;
    }

    nav a {
        display: none;
    }

    nav.open a {
        display: block;
    }
}
</style>
</head>

<body>

<nav id="navbar">
    <span id="menu" onclick="toggleMenu()">☰ Menu</span>

    <a href="#home">Home</a>
    <a href="#about">About</a>
    <a href="#services">Services</a>
    <a href="#contact">Contact</a>
</nav>

<h1 id="home">Welcome to My Website</h1>

<script>
function toggleMenu() {
    document.getElementById("navbar")
    .classList.toggle("open");
}
</script>

</body>
</html>''')], "मोबाईल आकारात (600px पेक्षा लहान) ☰ Menu दिसतो – त्यावर click करून Menu उघडा.", ""),
("Create a Webpage using CSS Flexbox", "To arrange elements using CSS Flexbox.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
<title>Flexbox Example</title>

<style>
.container {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-around;
    align-items: center;
    gap: 15px;
    background: lightgray;
    padding: 20px;
}

.box {
    background: steelblue;
    color: white;
    padding: 40px;
    flex: 1 1 150px;
    text-align: center;
}
</style>
</head>

<body>

<h1>CSS Flexbox Layout</h1>

<div class="container">

    <div class="box">HTML</div>

    <div class="box">CSS</div>

    <div class="box">JavaScript</div>

    <div class="box">Python</div>

</div>

</body>
</html>''')], "", ""),
("Create a Webpage using CSS Grid Layout", "To create a grid-based layout using CSS Grid.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
<title>CSS Grid Example</title>

<style>
.container {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 15px;
}

.box {
    background: navy;
    color: white;
    padding: 40px;
    text-align: center;
    font-size: 20px;
}

@media(max-width:600px) {
    .container {
        grid-template-columns: 1fr;
    }
}
</style>
</head>

<body>

<h1>CSS Grid Layout</h1>

<div class="container">

    <div class="box">Box 1</div>
    <div class="box">Box 2</div>
    <div class="box">Box 3</div>
    <div class="box">Box 4</div>
    <div class="box">Box 5</div>
    <div class="box">Box 6</div>

</div>

</body>
</html>''')], "", ""),
]

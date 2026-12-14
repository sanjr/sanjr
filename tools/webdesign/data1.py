# Web Design – HTML practicals 1 to 35 (title, aim, files, note, exercise)
P = [
("Create a Simple HTML Document", "To create a basic HTML webpage.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>My First Webpage</title>
</head>
<body>
    <h1>Welcome to HTML</h1>
    <p>This is my first HTML program.</p>
</body>
</html>''')], "", ""),
("Display Heading Tags H1 to H6", "To demonstrate all six HTML heading tags.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Heading Tags</title>
</head>
<body>
    <h1>Heading 1</h1>
    <h2>Heading 2</h2>
    <h3>Heading 3</h3>
    <h4>Heading 4</h4>
    <h5>Heading 5</h5>
    <h6>Heading 6</h6>
</body>
</html>''')], "", ""),
("Display Paragraph using P Tag", "To display paragraphs using HTML.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Paragraph Example</title>
</head>
<body>
    <h1>About Computer</h1>

    <p>A computer is an electronic device.</p>

    <p>It accepts data, processes it
    and produces useful information.</p>
</body>
</html>''')], "", ""),
("Line Break and Horizontal Line", "To demonstrate BR and HR tags.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Line Break and HR</title>
</head>
<body>
    <h1>My Introduction</h1>

    My name is Sanjay.<br>
    I am a Computer Instructor.<br>
    I teach HTML.

    <hr>

    <h2>My Institute</h2>
    Government ITI Belapur.
</body>
</html>''')], "", ""),
("Bold, Italic and Underline", "To apply text formatting tags.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Text Formatting</title>
</head>
<body>
    <h1>HTML Text Formatting</h1>

    <b>Bold Text</b><br>
    <strong>Important Text</strong><br>
    <i>Italic Text</i><br>
    <em>Emphasized Text</em><br>
    <u>Underlined Text</u><br>
    <del>Deleted Text</del><br>
    <mark>Highlighted Text</mark>
</body>
</html>''')], "", ""),
("Superscript and Subscript", "To demonstrate SUP and SUB tags.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Superscript and Subscript</title>
</head>
<body>
    <h2>Mathematical Formula</h2>
    <p>Square: X<sup>2</sup></p>
    <p>Cube: X<sup>3</sup></p>

    <h2>Chemical Formula</h2>
    <p>Water: H<sub>2</sub>O</p>
    <p>Carbon Dioxide: CO<sub>2</sub></p>
</body>
</html>''')], "", ""),
("Change Font, Size and Color", "To format text using CSS.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Font Formatting</title>
</head>
<body>
    <h1 style="color:blue;">Welcome to HTML</h1>

    <p style="font-size:24px;">
        This is Large Text.
    </p>

    <p style="font-family:Arial;">
        This is Arial Font.
    </p>

    <p style="color:red;">
        This is Red Color Text.
    </p>
</body>
</html>''')], "", ""),
("Set Background Color", "To change webpage background color.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Background Color</title>
</head>
<body style="background-color:lightblue;">

    <h1>My Webpage</h1>
    <p>Welcome to HTML Programming.</p>

</body>
</html>''')], "", ""),
("Ordered List", "To create an ordered list.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Ordered List</title>
</head>
<body>
    <h1>Programming Languages</h1>

    <ol>
        <li>HTML</li>
        <li>CSS</li>
        <li>JavaScript</li>
        <li>Python</li>
        <li>PHP</li>
    </ol>

</body>
</html>''')], "", ""),
("Unordered List", "To create an unordered list.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Unordered List</title>
</head>
<body>
    <h1>Computer Hardware</h1>

    <ul>
        <li>Monitor</li>
        <li>Keyboard</li>
        <li>Mouse</li>
        <li>CPU</li>
        <li>Printer</li>
    </ul>

</body>
</html>''')], "", ""),
("Description List", "To create a description list using DL, DT and DD tags.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Description List</title>
</head>
<body>
    <h1>Computer Courses</h1>

    <dl>
        <dt>HTML</dt>
        <dd>HyperText Markup Language</dd>

        <dt>CSS</dt>
        <dd>Cascading Style Sheets</dd>

        <dt>PHP</dt>
        <dd>Hypertext Preprocessor</dd>
    </dl>
</body>
</html>''')], "", ""),
("Display an Image", "To insert an image using IMG tag.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Image Example</title>
</head>
<body>
    <h1>Computer Image</h1>

    <img src="computer.jpg"
         alt="Computer Image"
         width="400"
         height="250">
</body>
</html>''')], "computer.jpg ही Image HTML फाईलच्या त्याच Folder मध्ये ठेवा.", ""),
("Create a Hyperlink", "To create hyperlinks using Anchor tag.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Hyperlink Example</title>
</head>
<body>
    <h1>Useful Websites</h1>

    <a href="https://www.google.com">Google</a>
    <br><br>

    <a href="https://www.youtube.com">YouTube</a>
    <br><br>

    <a href="https://www.wikipedia.org">Wikipedia</a>
</body>
</html>''')], "", ""),
("Open Link in New Tab", "To open hyperlinks in a new browser tab.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Open New Tab</title>
</head>
<body>
    <h1>Visit Websites</h1>

    <a href="https://www.google.com"
       target="_blank"
       rel="noopener noreferrer">
       Open Google
    </a>

    <br><br>

    <a href="https://www.youtube.com"
       target="_blank"
       rel="noopener noreferrer">
       Open YouTube
    </a>
</body>
</html>''')], "", ""),
("Create HTML Table", "To create a table using TABLE, TR, TH and TD tags.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>HTML Table</title>
</head>
<body>
    <h1>Student Information</h1>

    <table border="1" cellpadding="10">
        <tr>
            <th>Roll No</th>
            <th>Name</th>
            <th>Trade</th>
        </tr>

        <tr>
            <td>101</td>
            <td>Rahul</td>
            <td>COPA</td>
        </tr>

        <tr>
            <td>102</td>
            <td>Amit</td>
            <td>Fitter</td>
        </tr>

        <tr>
            <td>103</td>
            <td>Priya</td>
            <td>COPA</td>
        </tr>
    </table>
</body>
</html>''')], "", ""),
("Student Information Table", "To display student details in tabular format.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Student Details</title>
</head>
<body>
    <h1>ITI Student Details</h1>

    <table border="1" cellpadding="10">
        <tr>
            <th>Sr.No</th>
            <th>Student Name</th>
            <th>Trade</th>
            <th>Marks</th>
        </tr>

        <tr>
            <td>1</td>
            <td>Rahul Patil</td>
            <td>COPA</td>
            <td>85</td>
        </tr>

        <tr>
            <td>2</td>
            <td>Amit Sharma</td>
            <td>COPA</td>
            <td>90</td>
        </tr>

        <tr>
            <td>3</td>
            <td>Priya More</td>
            <td>COPA</td>
            <td>95</td>
        </tr>
    </table>
</body>
</html>''')], "", ""),
("Table Border, Cellpadding and Cellspacing", "To demonstrate table formatting attributes.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Table Formatting</title>
</head>
<body>
    <h1>Table Formatting</h1>

    <table border="2"
           cellpadding="15"
           cellspacing="5">

        <tr>
            <th>Subject</th>
            <th>Marks</th>
        </tr>

        <tr>
            <td>HTML</td>
            <td>90</td>
        </tr>

        <tr>
            <td>CSS</td>
            <td>85</td>
        </tr>

    </table>
</body>
</html>''')], "Cellpadding आणि Cellspacing हे जुने HTML attributes आहेत. आधुनिक वेबसाइटमध्ये CSS वापरणे योग्य आहे.", ""),
("Rowspan and Colspan", "To merge table rows and columns.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Rowspan and Colspan</title>
</head>
<body>
    <h1>Student Marksheet</h1>

    <table border="1" cellpadding="10">
        <tr>
            <th rowspan="2">Name</th>
            <th colspan="2">Marks</th>
        </tr>

        <tr>
            <th>Theory</th>
            <th>Practical</th>
        </tr>

        <tr>
            <td>Rahul</td>
            <td>80</td>
            <td>90</td>
        </tr>

        <tr>
            <td>Amit</td>
            <td>85</td>
            <td>95</td>
        </tr>
    </table>
</body>
</html>''')], "", ""),
("Insert Audio", "To add audio to a webpage using AUDIO tag.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Audio Example</title>
</head>
<body>
    <h1>HTML Audio Player</h1>

    <audio controls>
        <source src="music.mp3" type="audio/mpeg">
        Your browser does not support audio.
    </audio>

</body>
</html>''')], "music.mp3 फाईल HTML फाईलच्या त्याच Folder मध्ये ठेवा.", ""),
("Insert Video", "To insert a video using VIDEO tag.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Video Example</title>
</head>
<body>
    <h1>HTML Video Player</h1>

    <video width="500" height="300" controls>
        <source src="video.mp4" type="video/mp4">
        Your browser does not support video.
    </video>

</body>
</html>''')], "video.mp4 फाईल HTML फाईलच्या त्याच Folder मध्ये ठेवा.", ""),
("Student Registration Form", "To create a student registration form.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Student Registration</title>
</head>
<body>
    <h1>Student Registration Form</h1>

    <form>
        Name:
        <input type="text" name="name">
        <br><br>

        Email:
        <input type="email" name="email">
        <br><br>

        Password:
        <input type="password" name="password">
        <br><br>

        Date of Birth:
        <input type="date" name="dob">
        <br><br>

        Gender:
        <input type="radio" name="gender" value="Male"> Male
        <input type="radio" name="gender" value="Female"> Female
        <br><br>

        Trade:
        <select name="trade">
            <option>COPA</option>
            <option>Fitter</option>
            <option>Electrician</option>
            <option>Welder</option>
        </select>
        <br><br>

        Address:
        <textarea name="address"></textarea>
        <br><br>

        <input type="submit" value="Register">
        <input type="reset" value="Clear">
    </form>
</body>
</html>''')], "", ""),
("Login Form", "To create a login form using HTML.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Login Form</title>
</head>
<body>
    <h1>Student Login</h1>

    <form>
        <label>Username:</label><br>
        <input type="text" name="username" required>
        <br><br>

        <label>Password:</label><br>
        <input type="password" name="password" required>
        <br><br>

        <input type="submit" value="Login">
    </form>
</body>
</html>''')], "", ""),
("Radio Button and Checkbox", "To demonstrate radio buttons and checkboxes.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Radio and Checkbox</title>
</head>
<body>
    <h1>Student Details</h1>

    <form>
        <h3>Select Gender</h3>

        <input type="radio" name="gender" value="Male">
        Male

        <input type="radio" name="gender" value="Female">
        Female

        <h3>Select Skills</h3>

        <input type="checkbox" name="skill" value="HTML">
        HTML

        <input type="checkbox" name="skill" value="CSS">
        CSS

        <input type="checkbox" name="skill" value="JavaScript">
        JavaScript

        <input type="checkbox" name="skill" value="Python">
        Python
    </form>
</body>
</html>''')], "", ""),
("Dropdown List", "To create a dropdown list using SELECT tag.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Dropdown List</title>
</head>
<body>
    <h1>Select Your Trade</h1>

    <form>
        <label>Choose Trade:</label>

        <select name="trade">
            <option value="">Select Trade</option>
            <option value="COPA">COPA</option>
            <option value="Fitter">Fitter</option>
            <option value="Welder">Welder</option>
            <option value="Turner">Turner</option>
            <option value="Electrician">Electrician</option>
        </select>

    </form>
</body>
</html>''')], "", ""),
("Textarea for Address", "To accept multiline address from users.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Address Form</title>
</head>
<body>
    <h1>Address Information</h1>

    <form>
        <label>Student Name:</label><br>
        <input type="text" name="name">
        <br><br>

        <label>Full Address:</label><br>
        <textarea name="address"
                  rows="6"
                  cols="40"
                  placeholder="Enter your address">
        </textarea>
        <br><br>

        <input type="submit" value="Submit">
    </form>
</body>
</html>''')], "", ""),
("Submit and Reset Buttons", "To demonstrate form submit and reset buttons.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Submit and Reset</title>
</head>
<body>
    <h1>Student Form</h1>

    <form>
        Name:
        <input type="text" name="name">
        <br><br>

        Email:
        <input type="email" name="email">
        <br><br>

        Mobile:
        <input type="tel" name="mobile">
        <br><br>

        <input type="submit" value="Submit Form">
        <input type="reset" value="Reset Form">
    </form>
</body>
</html>''')], "", ""),
("Job Application Form", "To design a job application form.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Job Application</title>
</head>
<body>
    <h1>Job Application Form</h1>

    <form>
        Full Name:<br>
        <input type="text" required>
        <br><br>

        Email:<br>
        <input type="email" required>
        <br><br>

        Mobile Number:<br>
        <input type="tel" required>
        <br><br>

        Qualification:<br>
        <select>
            <option>10th</option>
            <option>12th</option>
            <option>ITI</option>
            <option>Diploma</option>
            <option>Degree</option>
        </select>
        <br><br>

        Applying For:<br>
        <input type="text">
        <br><br>

        Upload Resume:<br>
        <input type="file" accept=".pdf,.doc,.docx">
        <br><br>

        <input type="submit" value="Apply Now">
        <input type="reset" value="Clear">
    </form>
</body>
</html>''')], "", ""),
("College Admission Form", "To create a college admission form.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>College Admission Form</title>
</head>
<body>
    <h1>College Admission Form</h1>

    <form>
        Student Name:
        <input type="text" required>
        <br><br>

        Father's Name:
        <input type="text">
        <br><br>

        Date of Birth:
        <input type="date">
        <br><br>

        Gender:
        <input type="radio" name="gender"> Male
        <input type="radio" name="gender"> Female
        <br><br>

        Select Course:
        <select>
            <option>Computer Science</option>
            <option>Information Technology</option>
            <option>Electronics</option>
            <option>Mechanical</option>
        </select>
        <br><br>

        Address:
        <textarea rows="4" cols="30"></textarea>
        <br><br>

        Upload Photo:
        <input type="file" accept="image/*">
        <br><br>

        <input type="submit" value="Submit Admission">
    </form>
</body>
</html>''')], "", ""),
("Feedback Form", "To create a feedback form.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Feedback Form</title>
</head>
<body>
    <h1>Student Feedback Form</h1>

    <form>
        Student Name:
        <input type="text">
        <br><br>

        Email:
        <input type="email">
        <br><br>

        Rate Our Teaching:
        <br>

        <input type="radio" name="rating" value="Excellent">
        Excellent

        <input type="radio" name="rating" value="Good">
        Good

        <input type="radio" name="rating" value="Average">
        Average

        <br><br>

        Your Feedback:
        <br>

        <textarea rows="5" cols="40"></textarea>
        <br><br>

        <input type="submit" value="Send Feedback">
    </form>
</body>
</html>''')], "", ""),
("HTML5 Input Types", "To demonstrate different HTML5 input types.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>HTML5 Input Types</title>
</head>
<body>
    <h1>HTML5 Input Types</h1>

    <form>
        Text:
        <input type="text">
        <br><br>

        Email:
        <input type="email">
        <br><br>

        Password:
        <input type="password">
        <br><br>

        Number:
        <input type="number" min="1" max="100">
        <br><br>

        Date:
        <input type="date">
        <br><br>

        Time:
        <input type="time">
        <br><br>

        Color:
        <input type="color">
        <br><br>

        Range:
        <input type="range" min="0" max="100">
        <br><br>

        URL:
        <input type="url">
        <br><br>

        Search:
        <input type="search">
        <br><br>

        Telephone:
        <input type="tel">
        <br><br>

        File:
        <input type="file">
        <br><br>

        <input type="submit" value="Submit">
    </form>
</body>
</html>''')], "", ""),
("HTML5 Form Validation", "To demonstrate Required, Placeholder, Pattern and other validation attributes.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>HTML Form Validation</title>
</head>
<body>
    <h1>Registration Form</h1>

    <form>
        Name:
        <input type="text"
               placeholder="Enter your name"
               required>
        <br><br>

        Email:
        <input type="email"
               placeholder="Enter email"
               required>
        <br><br>

        Mobile:
        <input type="tel"
               pattern="[0-9]{10}"
               placeholder="10 digit mobile number"
               required>
        <br><br>

        Age:
        <input type="number"
               min="18"
               max="60"
               required>
        <br><br>

        Password:
        <input type="password"
               minlength="6"
               required>
        <br><br>

        <input type="submit" value="Register">
        <input type="reset" value="Clear">
    </form>
</body>
</html>''')], "", ""),
("Student Marksheet using HTML Table", "To create a student marksheet using HTML table.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Student Marksheet</title>
</head>
<body>
    <h1 align="center">STUDENT MARKSHEET</h1>

    <p>Name: Rahul Patil</p>
    <p>Roll Number: 101</p>
    <p>Trade: COPA</p>

    <table border="1" cellpadding="10"
           cellspacing="0" width="60%">

        <tr>
            <th>Subject</th>
            <th>Maximum Marks</th>
            <th>Obtained Marks</th>
        </tr>

        <tr>
            <td>HTML</td>
            <td>100</td>
            <td>85</td>
        </tr>

        <tr>
            <td>CSS</td>
            <td>100</td>
            <td>90</td>
        </tr>

        <tr>
            <td>JavaScript</td>
            <td>100</td>
            <td>80</td>
        </tr>

        <tr>
            <td>Computer Fundamentals</td>
            <td>100</td>
            <td>95</td>
        </tr>

        <tr>
            <th>Total</th>
            <th>400</th>
            <th>350</th>
        </tr>
    </table>

    <h3>Percentage: 87.5%</h3>
    <h3>Result: PASS</h3>
</body>
</html>''')], "", ""),
("Weekly Timetable using HTML Table", "To design a weekly timetable.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Weekly Timetable</title>
</head>
<body>
    <h1 align="center">COPA WEEKLY TIMETABLE</h1>

    <table border="1" cellpadding="12"
           cellspacing="0" width="100%">

        <tr>
            <th>Day</th>
            <th>9 AM - 10 AM</th>
            <th>10 AM - 11 AM</th>
            <th>11 AM - 12 PM</th>
            <th>12 PM - 1 PM</th>
        </tr>

        <tr>
            <td>Monday</td>
            <td>HTML</td>
            <td>CSS</td>
            <td>Practical</td>
            <td>Python</td>
        </tr>

        <tr>
            <td>Tuesday</td>
            <td>Computer</td>
            <td>HTML</td>
            <td>Practical</td>
            <td>JavaScript</td>
        </tr>

        <tr>
            <td>Wednesday</td>
            <td>CSS</td>
            <td>Python</td>
            <td>Practical</td>
            <td>HTML</td>
        </tr>

        <tr>
            <td>Thursday</td>
            <td>JavaScript</td>
            <td>HTML</td>
            <td>Practical</td>
            <td>CSS</td>
        </tr>

        <tr>
            <td>Friday</td>
            <td>Python</td>
            <td>Computer</td>
            <td>Practical</td>
            <td>Project</td>
        </tr>
    </table>
</body>
</html>''')], "", ""),
("Create a College Website Home Page", "To create a simple college website homepage.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>College Website</title>
</head>
<body style="margin:0;">

    <header style="background:navy;
                   color:white;
                   text-align:center;
                   padding:20px;">

        <h1>ABC College</h1>
        <p>Education for Better Future</p>
    </header>

    <nav style="background:lightblue;
                padding:15px;
                text-align:center;">

        <a href="#home">Home</a> |
        <a href="#about">About</a> |
        <a href="#courses">Courses</a> |
        <a href="#contact">Contact</a>
    </nav>

    <section id="home"
             style="padding:30px;text-align:center;">

        <h2>Welcome to ABC College</h2>
        <p>Welcome to our educational institution.</p>
        <img src="college.jpg"
             alt="College Building"
             width="400">
    </section>

    <section id="about" style="padding:20px;">
        <h2>About Us</h2>
        <p>ABC College provides quality education
           and practical training to students.</p>
    </section>

    <section id="courses" style="padding:20px;">
        <h2>Our Courses</h2>
        <ul>
            <li>Computer Science</li>
            <li>Information Technology</li>
            <li>Mechanical Engineering</li>
        </ul>
    </section>

    <section id="contact" style="padding:20px;">
        <h2>Contact Us</h2>
        <p>Email: info@abccollege.com</p>
        <p>Phone: 9876543210</p>
    </section>

    <footer style="background:navy;
                   color:white;
                   text-align:center;
                   padding:15px;">

        <p>Copyright 2026 ABC College</p>
    </footer>

</body>
</html>''')], "college.jpg ही Image HTML फाईलच्या त्याच Folder मध्ये ठेवा.", ""),
("Create Navigation Menu", "To create a navigation menu using HTML and CSS.", [("index.html", r'''<!DOCTYPE html>
<html>
<head>
    <title>Navigation Menu</title>

    <style>
        body {
            margin: 0;
            font-family: Arial;
        }

        nav {
            background-color: #003366;
            padding: 15px;
        }

        nav a {
            color: white;
            text-decoration: none;
            padding: 15px;
            display: inline-block;
        }

        nav a:hover {
            background-color: orange;
            color: black;
        }
    </style>
</head>
<body>

    <nav>
        <a href="#home">Home</a>
        <a href="#about">About</a>
        <a href="#services">Services</a>
        <a href="#contact">Contact</a>
    </nav>

    <section id="home">
        <h1>Welcome to My Website</h1>
        <p>This is the Home Page.</p>
    </section>

    <section id="about">
        <h2>About Us</h2>
        <p>We provide computer education.</p>
    </section>

    <section id="services">
        <h2>Our Services</h2>
        <p>HTML, CSS and Programming Courses.</p>
    </section>

    <section id="contact">
        <h2>Contact</h2>
        <p>Email: info@example.com</p>
    </section>

</body>
</html>''')], "", ""),
]

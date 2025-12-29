# Module 4: Web Development Basics
## Weeks 25-28 | Build Your Own Websites!

### 🌐 Welcome to Web Development!

Amazing job on learning Python! Now you're going to learn how to create websites - the same technology that powers YouTube, Google, and your favorite games' websites!

### 📚 What You'll Learn

By the end of this module, you'll be able to:
- [ ] Create web pages with HTML
- [ ] Style websites with CSS to make them look awesome
- [ ] Connect your Python code to websites
- [ ] Publish your own portfolio website
- [ ] Show off all your projects online!

### 🛠️ Setup (Do This First!)

**Step 1: Create Your Web Projects Folder**
1. Create a new folder called "WebProjects" in your main project folder
2. Inside, create folders: "Week25", "Week26", "Week27", "Week28"

**Step 2: Choose Your Text Editor**
- Continue using VS Code (it works great for web development!)
- Install "Live Server" extension in VS Code:
  - Click Extensions icon (left sidebar)
  - Search "Live Server"
  - Click Install

**Step 3: Test Your Setup**
1. Create a file: `test.html`
2. Type: `<h1>Hello, Web!</h1>`
3. Right-click in the file → "Open with Live Server"
4. Your browser should open showing "Hello, Web!"

✅ If you see the message in your browser, you're ready!

---

## WEEK 25: HTML Basics - Building Web Pages

### What is HTML?

HTML (HyperText Markup Language) is like the skeleton of a website. It tells the browser what content to show:
- Headings (titles)
- Paragraphs (text)
- Images
- Links
- Lists
- And much more!

---

### Day 1: Your First Web Page

**Today's Goal**: Create a simple web page

**New Concepts**:
- HTML tags (like code containers)
- Basic page structure
- Headings and paragraphs

**Step-by-Step Activity**:

1. Create new file: `week25/day1.html`

2. Type this code:

```html
<!DOCTYPE html>
<html>
<head>
    <title>My First Web Page</title>
</head>
<body>
    <h1>Hello, World Wide Web!</h1>
    <h2>Welcome to My Page</h2>
    <h3>I'm Learning HTML!</h3>

    <p>This is my first paragraph. HTML is fun!</p>
    <p>This is another paragraph. I can create as many as I want!</p>

    <h2>About Me</h2>
    <p>My name is [Your Name] and I'm learning to code!</p>
    <p>I already know Python, and now I'm learning HTML!</p>
</body>
</html>
```

3. Right-click → "Open with Live Server" to see it in your browser!

**Understanding HTML Tags**:
- `<h1>` = Biggest heading
- `<h2>` = Second biggest heading
- `<h3>` = Third biggest heading
- `<p>` = Paragraph (regular text)
- Tags come in pairs: `<tag>content</tag>`

**Practice Challenges**:
- [ ] Add your name and age to the page
- [ ] Create 3 paragraphs about your hobbies
- [ ] Use all heading sizes (h1 through h6)

---

### Day 2: Lists and Links

**Today's Goal**: Add lists and clickable links

**New Concepts**:
- Ordered lists (numbered)
- Unordered lists (bullet points)
- Hyperlinks (links to other pages)

**Step-by-Step Activity**:

1. Create new file: `week25/day2.html`

2. Type this code:

```html
<!DOCTYPE html>
<html>
<head>
    <title>Lists and Links</title>
</head>
<body>
    <h1>My Favorite Things</h1>

    <h2>My Favorite Games (Ordered List)</h2>
    <ol>
        <li>Minecraft</li>
        <li>Roblox</li>
        <li>Among Us</li>
        <li>Fortnite</li>
    </ol>

    <h2>Things I Like (Bullet Points)</h2>
    <ul>
        <li>Coding in Python</li>
        <li>Playing video games</li>
        <li>Reading books</li>
        <li>Building things</li>
    </ul>

    <h2>Cool Websites to Visit</h2>
    <ul>
        <li><a href="https://scratch.mit.edu">Scratch</a></li>
        <li><a href="https://code.org">Code.org</a></li>
        <li><a href="https://python.org">Python.org</a></li>
    </ul>

    <p><a href="day1.html">Go back to my first page</a></p>
</body>
</html>
```

**Understanding Lists and Links**:
- `<ol>` = Ordered List (numbered: 1, 2, 3...)
- `<ul>` = Unordered List (bullet points)
- `<li>` = List Item (goes inside ol or ul)
- `<a href="url">Text</a>` = Link (anchor tag)

**Practice Challenges**:
- [ ] Create a list of your favorite foods
- [ ] Make a list of places you want to visit
- [ ] Add links to your favorite websites
- [ ] Create a "menu" page linking to other pages

---

### Day 3: Images and Colors

**Today's Goal**: Add images and basic styling

**New Concepts**:
- Adding images
- Image attributes (size, description)
- Basic inline styling

**Step-by-Step Activity**:

1. Create new file: `week25/day3.html`

2. Type this code:

```html
<!DOCTYPE html>
<html>
<head>
    <title>Images and Colors</title>
</head>
<body style="background-color: lightblue;">

    <h1 style="color: darkblue;">Welcome to My Colorful Page!</h1>

    <h2 style="color: green;">About Images</h2>
    <p>Here's an image from the internet:</p>
    <img src="https://via.placeholder.com/300x200/FF6B6B/FFFFFF?text=My+Cool+Image"
         alt="A placeholder image"
         width="300">

    <h2 style="color: purple;">My Favorite Things</h2>
    <p style="color: darkred;">
        I love learning to code! HTML makes it easy to create
        colorful and interesting web pages.
    </p>

    <h3 style="color: orange;">Colors I Can Use:</h3>
    <ul>
        <li style="color: red;">Red</li>
        <li style="color: blue;">Blue</li>
        <li style="color: green;">Green</li>
        <li style="color: purple;">Purple</li>
        <li style="color: orange;">Orange</li>
    </ul>

</body>
</html>
```

**Understanding Images**:
- `<img>` = Image tag (doesn't need closing tag!)
- `src="url"` = Source (where the image is)
- `alt="description"` = Alternative text (describes image)
- `width="300"` = How wide the image should be

**Practice Challenges**:
- [ ] Add your favorite colors to the page
- [ ] Find and add 3 images from the internet
- [ ] Create a rainbow list with different colored items
- [ ] Change the background color to your favorite color

---

### Day 4: Tables

**Today's Goal**: Organize information in tables

**Step-by-Step Activity**:

1. Create new file: `week25/day4.html`

2. Type this code:

```html
<!DOCTYPE html>
<html>
<head>
    <title>My Schedule</title>
</head>
<body>
    <h1>My Weekly Learning Schedule</h1>

    <table border="1">
        <tr>
            <th>Time</th>
            <th>Monday</th>
            <th>Tuesday</th>
            <th>Wednesday</th>
        </tr>
        <tr>
            <td>9:00 AM</td>
            <td>Math</td>
            <td>Science</td>
            <td>Reading</td>
        </tr>
        <tr>
            <td>10:00 AM</td>
            <td>Reading</td>
            <td>Math</td>
            <td>Science</td>
        </tr>
        <tr>
            <td>2:00 PM</td>
            <td>Coding</td>
            <td>Coding</td>
            <td>Coding</td>
        </tr>
    </table>

    <h2>My Favorite Games Ratings</h2>
    <table border="1">
        <tr>
            <th>Game</th>
            <th>Fun Level</th>
            <th>Difficulty</th>
        </tr>
        <tr>
            <td>Minecraft</td>
            <td>⭐⭐⭐⭐⭐</td>
            <td>Medium</td>
        </tr>
        <tr>
            <td>Roblox</td>
            <td>⭐⭐⭐⭐</td>
            <td>Easy</td>
        </tr>
    </table>

</body>
</html>
```

**Understanding Tables**:
- `<table>` = Creates a table
- `<tr>` = Table Row
- `<th>` = Table Header (bold headings)
- `<td>` = Table Data (regular cells)
- `border="1"` = Adds lines around cells

**Practice Challenges**:
- [ ] Create a table of your favorite books
- [ ] Make a comparison table (games, movies, or foods)
- [ ] Build a multiplication table (3x3 or 5x5)

---

### Day 5: Week 25 Project - All About Me Website

**Today's Goal**: Create a complete "About Me" website with multiple pages!

**Project Structure**:
```
Week25_Project/
  ├── index.html (home page)
  ├── about.html (about me page)
  ├── hobbies.html (hobbies page)
  └── favorites.html (favorites page)
```

**File 1: index.html** (Home Page)

```html
<!DOCTYPE html>
<html>
<head>
    <title>Welcome to My Website</title>
</head>
<body style="background-color: #E8F4F8; font-family: Arial;">

    <h1 style="color: #2C3E50; text-align: center;">
        🌟 Welcome to My Personal Website! 🌟
    </h1>

    <p style="text-align: center; font-size: 18px;">
        Hi! My name is [Your Name] and this is my website!
    </p>

    <hr>

    <h2 style="color: #3498DB;">Navigation Menu</h2>
    <ul style="font-size: 18px;">
        <li><a href="index.html">🏠 Home</a></li>
        <li><a href="about.html">👤 About Me</a></li>
        <li><a href="hobbies.html">🎮 My Hobbies</a></li>
        <li><a href="favorites.html">⭐ My Favorites</a></li>
    </ul>

    <hr>

    <h2 style="color: #E74C3C;">Quick Facts About Me</h2>
    <ul>
        <li>Age: [Your Age]</li>
        <li>Grade: 5th Grade</li>
        <li>Favorite Subject: Computer Science!</li>
        <li>Coding Experience: Python, Scratch, and HTML!</li>
    </ul>

    <h2 style="color: #9B59B6;">What I'm Learning</h2>
    <table border="1" style="border-collapse: collapse;">
        <tr style="background-color: #D5DBDB;">
            <th>Subject</th>
            <th>Status</th>
        </tr>
        <tr>
            <td>Scratch Programming</td>
            <td>✅ Completed</td>
        </tr>
        <tr>
            <td>Python Programming</td>
            <td>✅ Completed</td>
        </tr>
        <tr>
            <td>HTML & Web Development</td>
            <td>🔄 Currently Learning</td>
        </tr>
    </table>

    <hr>

    <p style="text-align: center;">
        <em>Created with ❤️ using HTML</em>
    </p>

</body>
</html>
```

**File 2: about.html**

```html
<!DOCTYPE html>
<html>
<head>
    <title>About Me</title>
</head>
<body style="background-color: #FFF5E6; font-family: Arial;">

    <h1 style="color: #E67E22;">👤 About Me</h1>

    <p><a href="index.html">← Back to Home</a></p>

    <h2>Who Am I?</h2>
    <p>
        Hi! I'm [Your Name], a 5th grader who loves coding and technology!
        I started learning programming with Scratch, then moved on to Python,
        and now I'm learning to build websites!
    </p>

    <h2>My Coding Journey</h2>
    <ol>
        <li><strong>Computer Fundamentals:</strong> Learned how computers work</li>
        <li><strong>Scratch:</strong> Created games and animations</li>
        <li><strong>Python:</strong> Built real programs and games</li>
        <li><strong>Web Development:</strong> Making websites! (That's now!)</li>
    </ol>

    <h2>Why I Love Coding</h2>
    <ul>
        <li>I can create my own games</li>
        <li>I can build cool websites</li>
        <li>I can solve problems with code</li>
        <li>It's like having superpowers!</li>
    </ul>

    <h2>My Goals</h2>
    <p>In the future, I want to:</p>
    <ul>
        <li>Create my own video game</li>
        <li>Build helpful apps for people</li>
        <li>Learn about artificial intelligence</li>
        <li>Maybe become a software engineer!</li>
    </ul>

</body>
</html>
```

**File 3: hobbies.html** - Complete this yourself with:
- A list of your hobbies
- Images related to your hobbies
- Descriptions of why you like each hobby

**File 4: favorites.html** - Complete this yourself with:
- Favorite games, books, movies, foods
- Use tables to organize information
- Add colors and styling

**Project Checklist**:
- [ ] All 4 pages created
- [ ] Navigation links work on every page
- [ ] At least 3 images included
- [ ] Used different heading sizes
- [ ] Added colors and styling
- [ ] Created at least one table
- [ ] Personalized with your own information

---

## WEEK 26: CSS - Making Websites Beautiful

### What is CSS?

CSS (Cascading Style Sheets) makes websites look beautiful! While HTML is the skeleton, CSS is the skin, clothes, and makeup!

---

### Day 6: Introduction to CSS

**Today's Goal**: Learn how to style web pages with CSS

**New Concepts**:
- Separate CSS files
- Selectors (choosing what to style)
- Colors, fonts, and sizes

**Step-by-Step Activity**:

1. Create two files:
   - `week26/day6.html`
   - `week26/styles.css`

**day6.html**:

```html
<!DOCTYPE html>
<html>
<head>
    <title>My Styled Page</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>

    <h1>Welcome to My Styled Website!</h1>
    <h2>CSS Makes Things Pretty!</h2>

    <p>This paragraph is styled with CSS!</p>
    <p>CSS is much better than inline styles.</p>

    <div class="box">
        <h3>This is a special box</h3>
        <p>It has its own styling!</p>
    </div>

</body>
</html>
```

**styles.css**:

```css
/* This is a CSS comment */

/* Style the body */
body {
    background-color: #F0F8FF;
    font-family: Arial, sans-serif;
    padding: 20px;
}

/* Style all h1 headings */
h1 {
    color: #2C3E50;
    text-align: center;
    font-size: 36px;
}

/* Style all h2 headings */
h2 {
    color: #3498DB;
    border-bottom: 3px solid #3498DB;
    padding-bottom: 10px;
}

/* Style all paragraphs */
p {
    color: #34495E;
    font-size: 18px;
    line-height: 1.6;
}

/* Style the special box */
.box {
    background-color: #FFE5B4;
    border: 3px solid #FF8C00;
    border-radius: 10px;
    padding: 20px;
    margin: 20px 0;
}
```

**Understanding CSS**:
- CSS files end in `.css`
- Link CSS with `<link rel="stylesheet" href="filename.css">`
- Format: `selector { property: value; }`
- Use `/* comments */` for notes

**Practice Challenges**:
- [ ] Change all the colors to your favorites
- [ ] Make headings bigger or smaller
- [ ] Change the font to something else
- [ ] Create another styled box

---

### Day 7: Colors and Backgrounds

**Today's Goal**: Master colors, backgrounds, and borders

**New CSS File** (`day7.css`):

```css
/* Fun with Colors and Backgrounds! */

body {
    background: linear-gradient(to bottom, #E0F7FF, #FFE0F7);
    font-family: 'Comic Sans MS', cursive;
    padding: 30px;
}

.rainbow-text {
    background: linear-gradient(to right, red, orange, yellow, green, blue, purple);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-size: 48px;
    font-weight: bold;
    text-align: center;
}

.cool-box {
    background-color: #FFD700;
    border: 5px dashed #FF1493;
    border-radius: 20px;
    padding: 20px;
    margin: 20px;
    box-shadow: 5px 5px 15px rgba(0,0,0,0.3);
}

.highlight {
    background-color: yellow;
    padding: 5px;
    border-radius: 5px;
}

/* Different border styles */
.solid-border { border: 3px solid blue; padding: 10px; margin: 10px; }
.dashed-border { border: 3px dashed green; padding: 10px; margin: 10px; }
.dotted-border { border: 3px dotted red; padding: 10px; margin: 10px; }
.rounded-border {
    border: 3px solid purple;
    border-radius: 25px;
    padding: 10px;
    margin: 10px;
}
```

**Color Options**:
- Color names: `red`, `blue`, `green`, etc.
- Hex codes: `#FF0000`, `#00FF00`, `#0000FF`
- RGB: `rgb(255, 0, 0)`
- RGBA (with transparency): `rgba(255, 0, 0, 0.5)`

**Practice Challenges**:
- [ ] Create a "Color Showcase" page with 10 different colors
- [ ] Make boxes with different border styles
- [ ] Create a gradient background
- [ ] Style a "highlight" class for important text

---

### Day 8: Layout and Spacing

**Today's Goal**: Learn to position and space elements

**New Concepts**:
- Margin (space outside elements)
- Padding (space inside elements)
- Width and height
- Center alignment

**CSS Example** (`day8.css`):

```css
/* Understanding Spacing */

.container {
    width: 80%;
    margin: 0 auto; /* Centers the container */
    background-color: white;
    padding: 30px;
}

.card {
    width: 300px;
    background-color: #F8F9FA;
    border: 2px solid #DEE2E6;
    border-radius: 10px;
    padding: 20px;
    margin: 20px;
    box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
}

.card h3 {
    margin-top: 0;
    color: #495057;
}

.card p {
    margin-bottom: 0;
    line-height: 1.6;
}

/* Spacing examples */
.no-space {
    margin: 0;
    padding: 0;
}

.lots-of-space {
    margin: 50px;
    padding: 50px;
}

.custom-spacing {
    margin-top: 20px;
    margin-bottom: 30px;
    margin-left: 10px;
    margin-right: 10px;
    padding: 15px 25px; /* top/bottom left/right */
}
```

**Understanding the Box Model**:
```
+----------------------------------+
|          MARGIN (outside)        |
|  +--------------------------+    |
|  |    BORDER                |    |
|  |  +--------------------+  |    |
|  |  |    PADDING         |  |    |
|  |  |  +-------------+   |  |    |
|  |  |  |   CONTENT   |   |  |    |
|  |  |  +-------------+   |  |    |
|  |  +--------------------+  |    |
|  +--------------------------+    |
+----------------------------------+
```

**Practice Challenges**:
- [ ] Create cards with different spacing
- [ ] Make a centered container
- [ ] Experiment with margins and padding
- [ ] Create a "photo gallery" layout

---

### Day 9: Fun Effects

**Today's Goal**: Add hover effects and animations

**CSS with Effects** (`day9.css`):

```css
/* Hover Effects and Animations */

.button {
    background-color: #4CAF50;
    color: white;
    padding: 15px 32px;
    text-align: center;
    display: inline-block;
    font-size: 16px;
    border: none;
    border-radius: 5px;
    cursor: pointer;
    transition: all 0.3s;
}

.button:hover {
    background-color: #45a049;
    transform: scale(1.1);
    box-shadow: 0 5px 15px rgba(0,0,0,0.3);
}

.bounce {
    animation: bounce-animation 2s infinite;
}

@keyframes bounce-animation {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-20px); }
}

.grow:hover {
    transform: scale(1.2);
    transition: transform 0.3s;
}

.rotate:hover {
    transform: rotate(360deg);
    transition: transform 0.5s;
}

.color-change:hover {
    background-color: #FF6B6B;
    color: white;
    transition: all 0.3s;
}
```

**Practice Challenges**:
- [ ] Create 5 different button styles with hover effects
- [ ] Make an image grow when you hover over it
- [ ] Create a spinning logo
- [ ] Design a menu with hover effects

---

### Day 10: Week 26 Project - Styled Portfolio

**Today's Goal**: Take your Week 25 website and make it BEAUTIFUL with CSS!

**Project Tasks**:
- [ ] Create a main CSS file (portfolio.css)
- [ ] Add a navigation menu with hover effects
- [ ] Style all headings consistently
- [ ] Create card designs for your projects
- [ ] Add a color scheme (pick 3-4 colors)
- [ ] Make it responsive (looks good on different screen sizes)

**Example CSS File**:

```css
/* Portfolio Website Styles */

/* Color Scheme */
:root {
    --primary-color: #3498DB;
    --secondary-color: #2ECC71;
    --accent-color: #E74C3C;
    --text-color: #2C3E50;
    --bg-color: #ECF0F1;
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Arial', sans-serif;
    background-color: var(--bg-color);
    color: var(--text-color);
    line-height: 1.6;
}

/* Header */
header {
    background: linear-gradient(135deg, var(--primary-color), var(--secondary-color));
    color: white;
    text-align: center;
    padding: 60px 20px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

header h1 {
    font-size: 48px;
    margin-bottom: 10px;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
}

/* Navigation */
nav {
    background-color: white;
    padding: 15px 0;
    box-shadow: 0 2px 5px rgba(0,0,0,0.1);
    position: sticky;
    top: 0;
    z-index: 100;
}

nav ul {
    list-style: none;
    text-align: center;
}

nav ul li {
    display: inline-block;
    margin: 0 15px;
}

nav ul li a {
    text-decoration: none;
    color: var(--text-color);
    font-weight: bold;
    padding: 10px 20px;
    border-radius: 5px;
    transition: all 0.3s;
}

nav ul li a:hover {
    background-color: var(--primary-color);
    color: white;
    transform: translateY(-2px);
}

/* Main Content */
.container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 40px 20px;
}

/* Section Styling */
section {
    background-color: white;
    margin: 30px 0;
    padding: 40px;
    border-radius: 10px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

section h2 {
    color: var(--primary-color);
    border-bottom: 3px solid var(--secondary-color);
    padding-bottom: 10px;
    margin-bottom: 20px;
    font-size: 32px;
}

/* Project Cards */
.project-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 30px;
    margin-top: 30px;
}

.project-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 30px;
    border-radius: 15px;
    box-shadow: 0 5px 15px rgba(0,0,0,0.2);
    transition: transform 0.3s, box-shadow 0.3s;
}

.project-card:hover {
    transform: translateY(-10px);
    box-shadow: 0 10px 25px rgba(0,0,0,0.3);
}

.project-card h3 {
    font-size: 24px;
    margin-bottom: 15px;
}

/* Skills List */
.skills-list {
    display: flex;
    flex-wrap: wrap;
    gap: 15px;
    margin-top: 20px;
}

.skill {
    background-color: var(--secondary-color);
    color: white;
    padding: 10px 20px;
    border-radius: 25px;
    font-weight: bold;
    transition: all 0.3s;
}

.skill:hover {
    background-color: var(--primary-color);
    transform: scale(1.1);
}

/* Footer */
footer {
    background-color: var(--text-color);
    color: white;
    text-align: center;
    padding: 30px;
    margin-top: 50px;
}

/* Responsive Design */
@media (max-width: 768px) {
    header h1 {
        font-size: 32px;
    }

    nav ul li {
        display: block;
        margin: 10px 0;
    }

    .project-grid {
        grid-template-columns: 1fr;
    }
}
```

---

## WEEK 27: Introduction to Flask (Python + Web)

### What is Flask?

Flask lets you use Python to create websites! Instead of just static pages, you can make websites that:
- Take user input
- Process data
- Show dynamic content
- Run your Python code!

---

### Day 11: Flask Setup

**Today's Goal**: Install Flask and create your first Flask app

**Step 1: Install Flask**

Open Terminal and type:
```bash
pip3 install flask
```

**Step 2: Create Your First Flask App**

Create file: `week27/app.py`

```python
# My First Flask App!
from flask import Flask

# Create Flask app
app = Flask(__name__)

# Home page route
@app.route('/')
def home():
    return '''
        <h1>Welcome to My Flask Website!</h1>
        <p>This website is powered by Python!</p>
        <p>How cool is that?!</p>
    '''

# About page route
@app.route('/about')
def about():
    return '''
        <h1>About Me</h1>
        <p>I'm learning Flask!</p>
        <a href="/">Go Home</a>
    '''

# Run the app
if __name__ == '__main__':
    app.run(debug=True)
```

**Step 3: Run Your Flask App**

1. Open Terminal
2. Navigate to week27 folder: `cd week27`
3. Run: `python3 app.py`
4. Open browser to: `http://127.0.0.1:5000`

You should see your website! 🎉

---

### Day 12: Flask Templates

**Today's Goal**: Use HTML templates with Flask

**Project Structure**:
```
week27/
  ├── app.py
  └── templates/
      ├── home.html
      └── about.html
```

**app.py**:
```python
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html', name='Bhagat')

@app.route('/about')
def about():
    skills = ['Python', 'Scratch', 'HTML', 'CSS', 'Flask']
    return render_template('about.html', skills=skills)

if __name__ == '__main__':
    app.run(debug=True)
```

**templates/home.html**:
```html
<!DOCTYPE html>
<html>
<head>
    <title>My Flask Site</title>
</head>
<body>
    <h1>Welcome, {{ name }}!</h1>
    <p>This page is created with Flask and Python!</p>
    <a href="/about">Learn About Me</a>
</body>
</html>
```

**templates/about.html**:
```html
<!DOCTYPE html>
<html>
<head>
    <title>About Me</title>
</head>
<body>
    <h1>My Skills</h1>
    <ul>
    {% for skill in skills %}
        <li>{{ skill }}</li>
    {% endfor %}
    </ul>
    <a href="/">Go Home</a>
</body>
</html>
```

**Understanding Flask Templates**:
- `{{ variable }}` - Shows a variable from Python
- `{% for item in list %}` - Loop through a list
- Templates go in `templates/` folder

---

### Day 13: Forms and User Input

**Today's Goal**: Create a form that processes user input

**app.py**:
```python
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('form.html')

@app.route('/greet', methods=['POST'])
def greet():
    name = request.form['name']
    age = request.form['age']
    hobby = request.form['hobby']

    return render_template('greet.html',
                         name=name,
                         age=age,
                         hobby=hobby)

if __name__ == '__main__':
    app.run(debug=True)
```

**templates/form.html**:
```html
<!DOCTYPE html>
<html>
<head>
    <title>Tell Me About You</title>
    <style>
        body {
            font-family: Arial;
            max-width: 500px;
            margin: 50px auto;
            padding: 20px;
            background-color: #f0f0f0;
        }
        .form-container {
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        input {
            width: 100%;
            padding: 10px;
            margin: 10px 0;
            border: 2px solid #ddd;
            border-radius: 5px;
            font-size: 16px;
        }
        button {
            background-color: #4CAF50;
            color: white;
            padding: 15px 30px;
            border: none;
            border-radius: 5px;
            font-size: 18px;
            cursor: pointer;
        }
        button:hover {
            background-color: #45a049;
        }
    </style>
</head>
<body>
    <div class="form-container">
        <h1>Tell Me About Yourself! 👋</h1>
        <form method="POST" action="/greet">
            <label>Your Name:</label>
            <input type="text" name="name" required>

            <label>Your Age:</label>
            <input type="number" name="age" required>

            <label>Your Favorite Hobby:</label>
            <input type="text" name="hobby" required>

            <button type="submit">Submit</button>
        </form>
    </div>
</body>
</html>
```

**templates/greet.html**:
```html
<!DOCTYPE html>
<html>
<head>
    <title>Nice to Meet You!</title>
    <style>
        body {
            font-family: Arial;
            max-width: 600px;
            margin: 50px auto;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            text-align: center;
        }
        .result {
            background: rgba(255,255,255,0.1);
            padding: 30px;
            border-radius: 15px;
            margin: 20px 0;
        }
    </style>
</head>
<body>
    <h1>🎉 Nice to Meet You! 🎉</h1>
    <div class="result">
        <h2>Here's what I learned:</h2>
        <p><strong>Name:</strong> {{ name }}</p>
        <p><strong>Age:</strong> {{ age }}</p>
        <p><strong>Favorite Hobby:</strong> {{ hobby }}</p>
    </div>
    <a href="/" style="color: white;">← Go Back</a>
</body>
</html>
```

---

### Day 14-15: Week 27 Project - Python Calculator Website

**Today's Goal**: Create a calculator that runs Python code on a website!

**Complete Flask Calculator Project** - Try building this yourself, using the concepts from Days 11-13!

**Features to Include**:
- [ ] Form with two numbers and operation selector
- [ ] Addition, subtraction, multiplication, division
- [ ] Display result on new page
- [ ] Error handling for division by zero
- [ ] Styled with CSS
- [ ] History of calculations (challenge!)

---

## WEEK 28: Final Portfolio Project

### Day 16-20: Build Your Complete Portfolio Website

**Today's Goal**: Create a professional portfolio showcasing ALL your work!

**Project Requirements**:

**Must Have**:
- [ ] Home page with introduction
- [ ] About Me page
- [ ] Projects showcase (Scratch, Python, Web projects)
- [ ] Skills list
- [ ] Contact information
- [ ] Beautiful CSS styling
- [ ] Flask-powered dynamic elements
- [ ] Responsive design (looks good on phones)

**Recommended Structure**:
```
Portfolio/
  ├── app.py
  ├── static/
  │   ├── style.css
  │   └── images/
  └── templates/
      ├── base.html (template that others inherit from)
      ├── home.html
      ├── about.html
      ├── projects.html
      └── contact.html
```

**Base Template Example** (`templates/base.html`):
```html
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}My Portfolio{% endblock %}</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
    <nav>
        <ul>
            <li><a href="/">Home</a></li>
            <li><a href="/about">About</a></li>
            <li><a href="/projects">Projects</a></li>
            <li><a href="/contact">Contact</a></li>
        </ul>
    </nav>

    <main>
        {% block content %}
        {% endblock %}
    </main>

    <footer>
        <p>&copy; 2025 [Your Name]. Created with Python & Flask!</p>
    </footer>
</body>
</html>
```

**Projects Showcase Ideas**:
- Screenshot of each project
- Description of what it does
- What you learned
- Link to code (if possible)
- Difficulty level stars (⭐⭐⭐)

---

## 🎯 Module 4 Completion Checklist

### Skills Mastered:
- [ ] Create web pages with HTML
- [ ] Style websites with CSS
- [ ] Use Flask to combine Python and web
- [ ] Create forms and process user input
- [ ] Build a complete portfolio website
- [ ] Understand how websites work
- [ ] Deploy local web applications

### Projects Completed:
- [ ] Week 25: All About Me Website (HTML)
- [ ] Week 26: Styled Portfolio (CSS)
- [ ] Week 27: Flask Calculator or Form App
- [ ] Week 28: Complete Portfolio Website

---

## 🚀 Congratulations!

You've completed Module 4! You can now:
- Build beautiful websites
- Style them with CSS
- Use Python to power websites
- Create dynamic web applications
- Show off your coding skills online

**Next up: Module 5 - Artificial Intelligence & Machine Learning!** 🤖

You're going to learn about AI, train machine learning models, and build intelligent applications!

---

## 📚 Extra Resources

### HTML & CSS Learning:
- W3Schools.com - Great reference
- freeCodeCamp - Free tutorials
- CSS-Tricks - Cool CSS techniques
- Codepen.io - See and share web creations

### Flask Resources:
- Flask official documentation (flask.palletsprojects.com)
- Flask tutorial for kids
- "Flask Web Development with Python" tutorials

### Inspiration:
- Look at websites you like
- Try to recreate simple parts
- Always be learning new techniques!

---

*Remember: Every website you visit was built with HTML, CSS, and programming. Now YOU have those skills too!* 🌐✨

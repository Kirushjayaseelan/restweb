# Ex.06 Complex Problem: Restaurant Website
## Date:27-11-20226

## AIM:
To develop a static Restaurant website to display the food items and services provided by them.

## DESIGN STEPS:

### Step 1:
Requirement collection.

### Step 2:
Creating the layout using HTML and CSS.

### Step 3:
Updating the sample content.

### Step 4:
Choose the appropriate style and color scheme.

### Step 5:
Validate the layout in various browsers.

### Step 6:
Validate the HTML code.

### Step 7:
Publish the website in Localhost.

## PROGRAM:
```
home.html:

<html>
<head>
  <title>Home</title>
  <link rel="stylesheet" href="home.css">
</head>
<body>
  <div class="nav">
    <a href="home.html">HOME</a>
    <a href="menu.html">MENU</a>
    <a href="administration.html">ADMIN</a>
    <a href="contact.html">CONTACT</a>
  </div>

  <h1>VANGA SAPDUVOM</h1>
  <h2>Sooru than Mukkiyam!</h2>
  <p class="quote"><b>EAT HEALTHY, STAY HEALTHY!!!</b></p>
  <p>One who knows hunger knows the value of a handful of rice; do not waste food.</p>

  <div class="pics">
    <img src="WhatsApp Image 2026-11-25 at 10.12.45 PM (1).jpeg">
    <img src="WhatsApp Image 2026-11-25 at 10.12.45 PM.jpeg">
  </div>

  <div class="footer">&copy; KIRUSH J-(26018924)</div>
</body>
</html>

menu.html:

<html>
<head>
  <title>Menu</title>
  <link rel="stylesheet" href="menu.css">
</head>
<body>
  <div class="nav">
    <a href="home.html">HOME</a>
    <a href="menu.html">MENU</a>
    <a href="administration.html">ADMIN</a>
    <a href="contact.html">CONTACT</a>
  </div>

  <h1>MENU</h1>

  <div class="cards">
    <div class="card"><img src="dosa.jpeg"><h3>Dosa</h3><p>Rs. 50</p></div>
    <div class="card"><img src="idly.jpeg"><h3>Idly</h3><p>Rs. 10</p></div>
    <div class="card"><img src="parotta.jpeg"><h3>Parotta</h3><p>Rs. 20</p></div>
    <div class="card"><img src="chapathi.jpeg"><h3>Chapathi</h3><p>Rs. 20</p></div>
    <div class="card"><img src="chapathi.jpeg"><h3>Chicken Biriyani</h3><p>Rs. 170</p></div>
  </div>

  <div class="footer">&copy; KIRUSH J-(26018924)</div>
</body>
</html>

administration.html:

<html>
<head>
  <title>Administration</title>
  <link rel="stylesheet" href="administration.css">
</head>
<body>
  <div class="nav">
    <a href="home.html">HOME</a>
    <a href="menu.html">MENU</a>
    <a href="administration.html">ADMIN</a>
    <a href="contact.html">CONTACT</a>
  </div>

  <h1>ADMINISTRATION TEAM</h1>

  <div class="cards">
    <div class="card" align="center"><img src="me.jpeg" ><h3>KIRUSH J</h3><p>FOUNDER</p></div>
    <div class="card" align="center"><img src="WhatsApp Image 2026-11-25 at 9.44.48 PM - Copy.jpeg" ><h3>SHERU BHAI</h3><p>Manager</p></div>
    <div class="card" align="center"><img src="spidey.jpeg" ><h3>SPIDEY</h3><p>CEO</p></div>
    <div class="card" align="center"><img src="WhatsApp Image 2026-11-25 at 9.44.49 PM.jpeg" ><h3>KAKASHI</h3><p>Executive Chef</p></div>
  </div>

  <div class="footer">&copy; KIRUSH J-(26018924)</div>
</body>
</html>

contact.html:

<html>
<head>
  <title>Contact</title>
  <link rel="stylesheet" href="contact.css">
</head>
<body>
  <div class="nav">
    <a href="home.html">HOME</a>
    <a href="menu.html">MENU</a>
    <a href="administration.html">ADMIN</a>
    <a href="contact.html">CONTACT</a>
  </div>

  <h1>CONTACT</h1>

  <div class="info">
    <h2>Visit us at:</h2>
    <p>Vanga Sapduvom<br>123, teacher's colony,<br>kodungaiyur, chennai-118</p>

    <h2>Phone:</h2>
    <p>+91 7397343738</p>

    <h2>Email ID:</h2>
    <p>sooru123@gmail.com</p>
  </div>

  <div class="footer">&copy; KIRUSH J-(26018924)</div>
</body>
</html>

home.css:

body 
{
    margin: 0;
    background-image: url("ok.jpeg");
    background-size: cover; 
    background-attachment: fixed;  
    color: gold; 
}
.nav 
{ 
    background-color: pink; 
    border: 5px; 
    width: 100%; 
    padding: 10px; 
    text-align: center; 
    position: fixed; 
    top: 0;
}
.nav a 
{ 
    color: darkblue; 
    margin: 0 20px; 
}
.footer 
{ 
    background-color: coral; 
    color: black; 
    width: 100%; 
    text-align: center; 
    padding: 3px; 
    position: fixed; 
    bottom: 0; 
}


h1 
{ 
    color: whitesmoke; 
    font-size: 80px; 
    margin: 80 0 0 20px; 
}
h2 
{ 
    font-weight: normal; 
    font-size: 35px; 
    margin: 0 0 0 25px; 
}
p 
{ 
    text-align: center; 
    font-size: 18px; 
}
.pics 
{ 
    text-align: center; 
}
.pics img 
{ 
    width: 400px; 
    height: 200px; 
    margin: 20px; 
}

menu.css:

body 
{
    margin: 0;
    background-image: url("ok.jpeg");
    background-size: cover; 
    background-attachment: fixed;  
    color: gold; 
}
.nav 
{ 
    background-color: pink; 
    border: 5px; 
    width: 100%; 
    padding: 10px; 
    text-align: center; 
    position: fixed; 
    top: 0;
}
.nav a 
{ 
    color: darkblue; 
    margin: 0 20px; 
}
.footer 
{ 
    background-color: coral; 
    color: black; 
    width: 100%; 
    text-align: center; 
    padding: 3px; 
    position: fixed; 
    bottom: 0; 
}


h1 
{ 
    color: whitesmoke; 
    font-size: 80px; 
    margin: 80 0 0 20px; 
}
h2 
{ 
    font-weight: normal; 
    font-size: 35px; 
    margin: 0 0 0 25px; 
}
p 
{ 
    text-align: center; 
    font-size: 18px; 
}
.cards {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 30px;
    padding-bottom: 60px;
}
.card {
    background: blueviolet;
    text-align: center;
    font-size: 18px;
    border-radius: 10px;
    padding: 20px;
    width: 150px;
    border: 3px rebeccapurple;
}
.card img {
    width: 150px;
    height: 300px;
    object-fit: cover;
    border-radius: 10px;
}

administration.css:
body 
{
    margin: 0;
    background-image: url("ok.jpeg");
    background-size: 300px; 
    background-attachment: fixed;  
    color: gold; 
}
.nav 
{ 
    background-color: pink; 
    border: 5px; 
    width: 100%; 
    padding: 10px; 
    text-align: center; 
    position: fixed; 
    top: 0;
}
.nav a 
{ 
    color: darkblue; 
    margin: 0 20px; 
}
.footer 
{ 
    background-color: coral; 
    color: black; 
    width: 100%; 
    text-align: center; 
    padding: 3px; 
    position: fixed; 
    bottom: 0; 
}


h1 
{ 
    color: whitesmoke; 
    font-size: 80px; 
    margin: 80 0 0 20px; 
}
h2 
{ 
    font-weight: normal; 
    font-size: 35px; 
    margin: 0 0 0 25px; 
}
p 
{ 
    text-align: center; 
    font-size: 18px; 
}
.cards {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 30px;
    padding-bottom: 60px;
}
.card {
    background: blueviolet;
    text-align: center;
    font-size: 18px;
    border-radius: 10px;
    padding: 20px;
    width: 150px;
    border: 3px rebeccapurple;
}
.card img {
    width: 150px;
    height: 300px;
    object-fit: cover;
    border-radius: 10px;
}

.pics 
{ 
    text-align: center; 
}
.pics img 
{ 
    width: 400px; 
    height: 200px; 
    margin: 20px; 
}

contact.css:

body 
{
    margin: 0;
    background-image: url("ok.jpeg");
    background-size: cover; 
    background-attachment: fixed;  
    color: gold; 
}
.nav 
{ 
    background-color: pink; 
    border: 5px; 
    width: 100%; 
    padding: 10px; 
    text-align: center; 
    position: fixed; 
    top: 0;
}
.nav a 
{ 
    color: darkblue; 
    margin: 0 20px; 
}
.footer 
{ 
    background-color: coral; 
    color: black; 
    width: 100%; 
    text-align: center; 
    padding: 3px; 
    position: fixed; 
    bottom: 0; 
}


h1 
{ 
    color: whitesmoke; 
    font-size: 80px; 
    margin: 80 0 0 20px; 
}
h2 
{ 
    font-weight: normal; 
    font-size: 35px; 
    margin: 0 0 0 25px; 
}
p 
{ 
    text-align: center; 
    font-size: 18px; 
}
.pics 
{ 
    text-align: center; 
}
.pics img 
{ 
    width: 400px; 
    height: 200px; 
    margin: 20px; 
}

```

## OUTPUT:
![alt text](<Screenshot 2026-11-27 162711.png>)
![alt text](<Screenshot 2026-11-27 162733.png>)
![alt text](<Screenshot 2026-11-27 162745.png>)
![alt text](<Screenshot 2026-11-27 162756.png>)
## RESULT:
The program for designing software company website using HTML and CSS is completed successfully.

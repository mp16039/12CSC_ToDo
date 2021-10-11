<head>
<Title>homepage</Title>
<link rel="stylesheet" href="/static/cssfile.css">    
</head>



<body>
  <!--####Sidebar####-->
<div class="sidebar">
<a href="http://127.0.0.1:8080/"><button type="submit", class="homebutton"></Button></a>
</div>

<div class="sidebar-contents">
<p>Username:</p>
<form action="/" method="POST">
    <input type="text" size="25" maxlength="100" name="username">
<p>Password:</p>
    <input type="text" size="25" maxlength="100" name="password">
<br>
<input type="submit" name="log_in" value="log in">
<br>
</form>
<p>Search:</p>
<form action="/new" method="POST">
    <input type="text" size="25" maxlength="100" name="task">
    <input type="submit" name="" value="🔍">
</form>
<br>
<p>‣ <a href="/">Homepage</a></p>
</div>



<!--####body section####-->
<div class="body-text">

<h1>Welcome</h1>

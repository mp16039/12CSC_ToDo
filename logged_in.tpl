<head>
<Title>Welcome back, {{account}}</Title>
<link rel="stylesheet" href="/static/cssfile.css">    
</head>

<body>
  <!--####Sidebar####-->
<div class="sidebar">
<a href="http://127.0.0.1:8080/"><button type="submit", class="homebutton"></Button></a>
</div>

<div class="sidebar-contents">
<p>Signed in as: <strong>{{account}}</strong></p>
<form action="/" method="POST">
<input type="submit" name="log_out" value="log out">
<br>
</form>
<p>Search:</p>
<form action="/new" method="POST">
    <input type="text" size="25" maxlength="100" name="task">
    <input type="submit" name="" value="🔍">
</form>
<br>
<p>‣ <a href="/">Homepage</a></p>
%i = 0 
%for table in table_names: 
  %i += 1
  %link = f"/table{i}"
  <p>‣ <a href="{{link}}">{{table}}</a></p>
%end
</div>



<!--####body section####-->
<div class="body-text">

<h1>Welcome</h1>

<!--To do tables-->
<h3>Todo lists:</h3>
%i = 0 
%for table in table_names: 
  %i += 1
  %link = f"/table{i}"
    <a href="{{link}}"><button>{{table}}</button></a>
%end
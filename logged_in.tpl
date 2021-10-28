<head>
<Title>Welcome back, {{account}}</Title>
<link rel="stylesheet" href="/static/cssfile.css">    
</head>

<body>
  <!--####Sidebar####-->
<div class="sidebar">
<a href="http://127.0.0.1:8080/"><button type="submit", class="homebutton"><img src="https://i.ibb.co/s9rkZNt/To-Do-Turtle.png" width="100%" height="100%"></Button></a>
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


<!--To do tables-->
<table style="width:100%;" border="1px">
%i = 0 
%for table in table_names: 
  %i += 1
  %link = f"/table{i}"
    <th><a href="{{link}}"><button style="width:100%;">{{table}}</button></a></th>
%end
</table>
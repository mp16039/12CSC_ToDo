<head>
<Title>todo</Title>
<link rel="stylesheet" href="static\Template.css"></link>    
</head>

<body>

<div class="sidebar">
<a href="http://127.0.0.1:8080/"><button type="submit", class="homebutton"></Button>
</a>

<div class="sidebar-contents">
<p>Username:</p>
<form action="/new" method="GET">
    <input type="text" size="25" maxlength="100" name="task">
  </form>
<p>Password:</p>
<form action="/new" method="GET">
    <input type="text" size="25" maxlength="100" name="task">
</form>
<br>
<input type="submit" name="log in" value="log in"></input>
<br>
<p>Search:</p>
<form action="/new" method="GET">
    <input type="text" size="25" maxlength="100" name="task">
    <input type="submit" name="" value="🔍">
</form>
<br>
<a href="http://127.0.0.1:8080/edit">Edit</a>
<a href="http://127.0.0.1:8080/edit">Save</a>
</div>

</div>
<div class="body-text">
%#template to generate a HTML table from a list of tuples (or list of lists, or tuple of tuples or ...)
<p>The open items are as follows:</p>
<table border="1">
%for row in rows:
  <tr>
  %for col in row:
    <td>{{col}}</td>
  %end
  </tr>
%end
</table>
</div>
</body>

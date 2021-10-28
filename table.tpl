<head>
<Title>{{table_name}}</Title>
<link rel="stylesheet" href="/static/cssfile.css">    
</head>


<body>
  <!--####Sidebar####-->
<div class="sidebar">
<form action="/" method="POST">
<a href="http://127.0.0.1:8080/"><button type="submit", class="homebutton"><img src="https://i.ibb.co/s9rkZNt/To-Do-Turtle.png" width="100%" height="100%"></Button></a>
</form>
</div>

<div class="sidebar-contents">
<p>Signed in as: <strong>{{account}}</strong></p>
<form action="/table{{no}}" method="POST">
<input type="submit" name="log_out" value="log out">
<br>
</form>
<p>Search:</p>
<form action="/table{{no}}" method="POST">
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
    <th><a href="{{link}}"><button style="width:100%;height:100%">{{table}}</button></a></th>
%end
</table>
<!--Edit mode popup window-->
%for row in rows:
  <div id="id:{{row[3]}}" class="w3-modal">
    <div class="w3-modal-content">
      <div class="w3-container">
        <span onclick="document.getElementById('id:{{row[3]}}').style.display='none'" style="cursor:pointer" class="w3-button w3-display-topright">❌</span>
          <!--table headers-->
          <h3>Edit mode</h3>
          <table border="1">
            <tr class="header">
            <th style="width:10%;">Name</th>
            <th style="width:1%;">Date</th>
            <th style="width:10%;">Task</th>
            </tr> 
            <form action="/table{{no}}" method="POST">
            <td><input name="edited_task:{{row[3]}}", value="{{row[0]}}", style="colour:gray;width:100%;background-color:rgb(148, 220, 220)" maxlength="35"></td>
            <td><input name="edited_time:{{row[3]}}", type="date" value="{{row[1]}}", style="colour:gray;width:100%;background-color:rgb(148, 220, 220)"></td>
            <td><input name="edited_description:{{row[3]}}", value="{{row[2]}}", style="colour:gray;width:100%;background-color:rgb(148, 220, 220)" maxlength="91"></td>
            </table>
            <input type="submit" name="submit:{{row[3]}}">
          </form>
        </div>
      </div>
    </div>
%end

<!--edit title-->
 <div id="title" class="w3-modal">
    <div class="w3-modal-content">
      <div class="w3-container">
        <span onclick="document.getElementById('title').style.display='none'" style="cursor:pointer" class="w3-button w3-display-topright">❌</span>
          <!--table headers-->
          <h3>Edit mode</h3>
            <form action="/table{{no}}" method="POST">
            <td><input name="edited_title", value="{{table_name}}", style="font-size:30px;colour:gray;background-color:rgb(148, 220, 220)"></td>
            <br><br>
            <input type="submit" name="update_title">
          </form>
        </div>
      </div>
    </div>

<!--uneditable-- page-->
<h3>{{table_name}}  <button onclick="document.getElementById('title').style.display='block'" class="w3-button w3-black" style="cursor:pointer">Rename</button>
</h3>   
      <p>
      <!--table headers-->
      <div style="overflow-x: hidden; overflow-y: scroll; height:60%;background-color:grey;">
      <table border="1">
      <tr class="header">
      <th style="width:10%;">Name</th>
      <th style="width:3%;">Date</th>
      <th style="width:25%;">Task</th>
      <th style="width:0%;">Edit</th>
      <th style="width:0%;">Done</th>
      </tr>
      <!--table content-->
     <form action="/table{{no}}" method="POST">
      %for row in rows:
      <tr>     
        <td>{{row[0]}}</td>
        <td>{{row[1]}}</td> 
        <td>{{row[2]}}</td> 
        <td><span onclick="document.getElementById('id:{{row[3]}}').style.display='block'" class="w3-button w3-black" style="width:100%;cursor:pointer">Edit</span></td>
        <td>
          <input type="checkbox" style="cursor:pointer" name="optionbox:{{row[3]}}" value="0">
        </td>
      </tr>  
      %end

      </table>
      </div>
      <table border="1">
      <th style="width:20%;"><input name="new_task", value="", style="color:grey;width:100%;background-color:rgb(148, 220, 220)", maxlength="35", placeholder="Name the task here"></th>
      <th style="width:10%;"><input name="new_time", type="date", value="" style="colour:grey;width:100%;background-color:rgb(148, 220, 220)", maxlength="10"></th>
      <th style="width:50%;"><input name="new_description", value="", style="color:grey;width:100%;background-color:rgb(148, 220, 220)", maxlength="91", placeholder="Describe the task here"></th>
      <th style="width:3%;"></th>
      <th style="width:1%;"><input type="submit" name="finalise" style="background-color:dark_green;width:100%;cursor:pointer" value="🗑️"></th>
      </table>   
      <input type="submit" name="add_button" value="+", style="cursor:pointer;olor:white; background-color:rgb(148, 220, 248); width:92%">
      </form>
 
      </p> 
         
</div>


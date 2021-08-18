<head>
<Title>homepage</Title>
<link rel="stylesheet" href="static\Template.css">    
</head>

<!--####script code####-->
  <script>
    function openTable(evt, cityName) {
      var i, tabcontent, tablinks;
      tabcontent = document.getElementsByClassName("tabcontent");
      for (i = 0; i < tabcontent.length; i++) {
        tabcontent[i].style.display = "none";
      }
      tablinks = document.getElementsByClassName("tablinks");
      for (i = 0; i < tablinks.length; i++) {
        tablinks[i].className = tablinks[i].className.replace(" active", "");
      }
      document.getElementById(cityName).style.display = "block";
      evt.currentTarget.className += " active";
    }

function myFunction() {
  var x = document.getElementsByTagName("TR");
  var i;
  for (i = 0; i < x.length; i++) {
  x[i].style.backgroundColor = "red";
}
}

// Get the element with id="defaultOpen" and click on it
document.getElementById("defaultOpen").click();

// Get the modal
var modal = document.getElementById("myModal");

// Get the button that opens the modal
var btn = document.getElementById("myBtn");

// Get the <span> element that closes the modal
var span = document.getElementsByClassName("close")[0];

// When the user clicks on the button, open the modal
btn.onclick = function() {
  modal.style.display = "block";
}

// When the user clicks on <span> (x), close the modal
span.onclick = function() {
  modal.style.display = "none";
}

// When the user clicks anywhere outside of the modal, close it
window.onclick = function(event) {
  if (event.target == modal) {
    modal.style.display = "none";
  }
}
</script>


<body>
  <!--####Sidebar####-->
<div class="sidebar">
<a href="http://127.0.0.1:8080/"><button type="submit", class="homebutton"></Button></a>
</div>

<div class="sidebar-contents">
<p>Username:</p>
<form action="/new" method="POST">
    <input type="text" size="25" maxlength="100" name="task">
  </form>
<p>Password:</p>
<form action="/new" method="POST">
    <input type="text" size="25" maxlength="100" name="task">
</form>
<br>
<input type="submit" name="log in" value="log in"></input>
<br>
<p>Search:</p>
<form action="/new" method="POST">
    <input type="text" size="25" maxlength="100" name="task">
    <input type="submit" name="" value="🔍">
</form>
<br>
<!--edit button -->
<div>
<button onclick="edit=true">
Edit
</button>
</div>

<!--save button -->
<button onclick="edit=false">
Save
</button>
</div>



<!--####body section####-->
<div class="body-text">

<h1>Welcome</h1>

<!--To do tables-->
<h3>Todo lists:</h3>

<!-- Tab links -->
<div class="tab">
    <button class="tablinks" onclick="openTable(event, 'table1')">Table1</button>
    <button class="tablinks" onclick="openTable(event, 'table2')">Table2</button>
    <button class="tablinks" onclick="openTable(event, 'table3')">Table3</button>
</div>

<!--Edit mode popup window-->
%for row in rows:
  <div id="id:{{row[3]}}" class="w3-modal">
    <div class="w3-modal-content">
      <div class="w3-container">
        <span onclick="document.getElementById('id:{{row[3]}}').style.display='none'" class="w3-button w3-display-topright">❌</span>
          <!--table headers-->
          <h3>Edit mode</h3>
          <table border="1">
            <tr class="header">
            <th style="width:10%;">Name</th>
            <th style="width:1%;">Date</th>
            <th style="width:10%;">Task</th>
            </tr> 
            <form action="/" method="POST">
            <td><input name="edited_task:{{row[3]}}", value="{{row[0]}}", style="colour:gray;width:100%;background-color:rgb(148, 220, 220)"></td>
            <td><input name="edited_time:{{row[3]}}", type="date" value="{{row[1]}}", style="colour:gray;width:100%;background-color:rgb(148, 220, 220)"></td>
            <td><input name="edited_description:{{row[3]}}", value="{{row[2]}}", style="colour:gray;width:100%;background-color:rgb(148, 220, 220)"></td>
            </table>
            <input type="submit" name="submit:{{row[3]}}">
          </form>
        </div>
      </div>
    </div>

%end

<!-- Tab content -->
<div id="table1" class="tabcontent" >
<span onclick="this.parentElement.style.display='none'">❌</span> 
<div class="w3-container">

<!--uneditable-- page-->

  <h3>Schoolwork</h3>    
      <p>
      <!--table headers-->
      <table border="1">
      <tr class="header">
      <th style="width:10%;">Name</th>
      <th style="width:1%;">Date</th>
      <th style="width:25%;">Task</th>
      <th style="width:1%;">Edit</th>
      <th style="width:1%;">Done</th>
      </tr>
      <!--table content-->
      %for row in rows:
      <tr>     
        <td>{{row[0]}}</td>
        <td>{{row[1]}}</td> 
        <td>{{row[2]}}</td> 
        <td><button onclick="document.getElementById('id:{{row[3]}}').style.display='block'" class="w3-button w3-black" style="width:100%;">Edit</button></td>
        <td>
          <form action="/" method="POST">
          <input type="submit" name="finalise" style="background-color:dark_green;width:100%;">
          <select name="optionbox:{{row[3]}}">
          <option value="1">open</option>
          <option value="0">closed</option>
          </select>
          </form>
        </td>
      </tr>  
      %end
      <form action="/" method="POST">
      <td><input name="new_task", value="", style="color:gray;width:100%;background-color:rgb(148, 220, 220)"></td>
      <td><input name="new_time", type="date", value="" style="colour:gray;width:100%;background-color:rgb(148, 220, 220)"></td>
      <td><input name="new_description", value="", style="color:gray;width:100%;background-color:rgb(148, 220, 220)"></td>
      <td></td>
      <td><input type="submit" name="finalise" style="background-color:dark_green;width:100%;"></td>
      </table>
      <input type="submit" name="add_button" value="+", style="color:white; background-color:rgb(148, 220, 248); width:92%">
      </form>
      </p> 
         
</div>
  
<div id="table2" class="tabcontent">
  <h3>Paris</h3>
  <p>Paris is the capital of France.</p>
</div>
  
<div id="table3" class="tabcontent">
  <h3>Tokyo</h3>
  <p>Tokyo is the capital of Japan.</p>
</div>


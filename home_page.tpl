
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
  
<!-- Tab content -->
<div id="table1" class="tabcontent" >
<span onclick="this.parentElement.style.display='none'">❌</span> 
<div class="w3-container">
  <button onclick="document.getElementById('id01').style.display='block'" class="w3-button w3-black">Edit</button>

  <div id="id01" class="w3-modal">
    <div class="w3-modal-content">
      <div class="w3-container">
        <span onclick="document.getElementById('id01').style.display='none'" class="w3-button w3-display-topright">&times;</span>
        <h3 contenteditable>Schoolwork</h3>   
        <p>
        <form action="/" method="GET">
        <!--table headers-->
        <table border="1">
        <tr class="header">
        <th style="width:10%;">Name</th>
        <th style="width:2%;">Date</th>
        <th style="width:10%;">Task</th>
        <th style="width:1%;">Done:</th>
        </tr>
      <!--table content-->
      %for row in rows:
        <tr>
        %for col in row:
          <td contenteditable=True><input name="task" value="{{col}}" style="width:100%;"></td>
        %end
        </tr>      
      %end
      </table>
      <input type="text" value=""size="100" maxlength="100" name="task">
      <input type="text" value=""size="100" maxlength="100" name="time">
      <input type="text" value="" size="100" maxlength="100" name="description">
      <input type="submit" name="save" value="save"
      </form>
      </p>  
      </div>
    </div>
  </div>
</div>

<!--uneditable-- page-->

  <h3>Schoolwork</h3>    
      <p>
      <!--table headers-->
      <table border="1">
      <tr class="header">
      <th style="width:10%;">Name</th>
      <th style="width:2%;">Date</th>
      <th style="width:10%;">Task</th>
      </tr>
      <!--table content-->
      %for row in rows:
        <tr>
        %for col in row:
          %if col != "":
            <td>{{col}}</td>
          %end
          %else:
            <td value="-"><td>
          %end
        %end
        </tr>
      %end
      </table>
      <form action="/" method="GET">
      <h6>New task:</h6>
      <input type="text" value="task"size=100 maxlength="100" name="task">
      <input type="text" value="time"size="20" maxlength="100" name="time">
      <input type="text" value="description" size="50" maxlength="100" name="description">
      <input type="submit" name="Add to table" value="addButton">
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


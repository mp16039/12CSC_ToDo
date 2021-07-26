
<head>
<Title>homepage</Title>
<link rel="stylesheet" href="static\Template.css">    
</head>

<body>


  <!--Sidebar-->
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
<a href="http://127.0.0.1:8080/edit">Edit</a>
<a href="http://127.0.0.1:8080/edit">Save</a>
</div>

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
    <h3 contenteditable>Schoolwork</h3>
        <p>
          <table border="1">
          <tr class="header">
          <th style="width:60%;">Name</th>
          <th style="width:40%;">Country</th>
          </tr>
          %for row in rows:
            <tr>
            %for col in row:
              <td contenteditable>{{col}}</td>
            %end
            </tr>
          %end
          </table>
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
    
    // Get the element with id="defaultOpen" and click on it
    document.getElementById("defaultOpen").click();
    </script>

<!-- Click on the <span> element to close the tab -->

    <div id="table1" class="tabcontent">
        <h3>Schoolwork</h3>
     
        <span onclick="this.parentElement.style.display='none'">x</span>
    </div>
</div>

</body>
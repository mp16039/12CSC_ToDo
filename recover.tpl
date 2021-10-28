<head>
<Title>homepage</Title>
<link rel="stylesheet" href="/static/cssfile.css">    
</head>

<script>
function myFunction() {
  var x = document.getElementById("password");
  if (x.type === "password") {
    x.type = "text";
  } else {
    x.type = "password";
  }
}
</script>
<script>
function password() {
  var x = document.getElementById("password2");
  if (x.type === "password") {
    x.type = "text";
  } else {
    x.type = "password";
  }
}
</script>
<script>
function confirmPassword() {
  var x = document.getElementById("password3");
  if (x.type === "password") {
    x.type = "text";
  } else {
    x.type = "password";
  }
}
</script>

<body>
  <!--####Sidebar####-->
<div class="sidebar">
<a href="http://127.0.0.1:8080/"><button type="submit", class="homebutton"><img src="https://i.ibb.co/s9rkZNt/To-Do-Turtle.png" width="100%" height="100%"></Button></a>
</div>
<div class="sidebar-contents">
<p>Username:</p>
<form action="/" method="POST">
    <input type="text" size="25" maxlength="100" name="username" value="{{username}}">
<p>Password:</p>
%if incorrect != False:
  <input type="submit" name="recover" value="forgot password?">
%end
    <input type="password" size="25" maxlength="100" name="password1" id="password" value="{{passcode}}">
<br>
<input type="checkbox" onclick="myFunction()">Show Password
<br>
<br>
<input type="submit" name="log_in" value="log in">
<br>
</form>
<br>
<p>‣ <a href="/">Homepage</a></p>
</div>

%if link != "True":
  <div class="w3-modal" style="display:block">
    <div class="w3-modal-content">
      <div class="w3-container">
        <form method="POST" action ="/">
          <h3>Link Expired</h3>
          <p>Sorry for the inconvenience</p>
          <br>
          <br>
          <p>Click here: <a href="http://127.0.0.1:8080/">Return to homepage</a></p>
        </form>
      </div>
    </div>
  </div>
%end

<!--####body section####-->
<div class="body-text">
 <h1>Forgot your password?</h1>
 
 <h5>Make a new password here:</h5>
 <form action="/{{code}}/recover" method="POST">
  <p>Password:</p>
  <input type="password" id="password2" name="password2" value="{{password2}}"
  %if len(password2) <= 0:
    %if field_error == "True":
      placeholder="Please fill here..."
    %end
  %end
  >
  %if password_error == "True":
    <p style="color:red"><em>Passwords are not the same</em></p>
  %end
  <p>Confirm password:</p>
  <input type="password" id="password3" name="password3" value="{{password3}}"
  %if len(password3) <= 0:
    %if field_error == "True":
      placeholder="Please fill here..."
    %end
  %end
  >
  <input type="checkbox" onclick="password(),confirmPassword()">Show Passwords
  <br>
  <input type="submit" name="change" value="Change password">
  </form>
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
 %if recover_error == "True":
    <p style="color:red"><em>Please check your email to recover your account</em></p>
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



<!--####body section####-->
<div class="body-text">
  <h1>Welcome to ToDo Turtle!</h1>
  <form action="/" method="POST">
  <div style="width:100%;background-color:white">
  <h3>Sign up here:</h3>
  <table border="1" style="width:100%">
  <td style="width:33.33%;top:0px">
  <h5>Step 1: Name your account</h5>
  <p>Username:</p>
  <input type="text" name="account_name" value="{{account_name}}"
    %if len(account_name) <= 0:
    %if field_error == "True":
      placeholder="Please fill here..."
    %end
  %end
  >
  %if username_error == "True":
    <p style="color:red"><em>This account already exists</em></p>
  %else:
    <br>
  %end
  <br><br><br><br>
  </td>
  <td style="width:33.33%">
  <h5>Step 2: Make a password</h5>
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
  </td>
  <td style="width:33.33%">
  <h5>Step 3: Authenticate account via email</h5>
  <p>Recovery email:</p>
  <input type="text" name="email" value="{{email}}"
  %if len(email) <= 0:
    %if field_error == "True":
      placeholder="Please fill here..."
    %end
  %end
  >
  %if email_error == "True":
    <p style="color:red"><em>Please check your email to sign up</em></p>
  %else:
    <br><br><br><br>
  %end
  <input type="submit" name="sign_up" value="sign up">
  </td>
  </table>
  </form>
  </div>
</div>
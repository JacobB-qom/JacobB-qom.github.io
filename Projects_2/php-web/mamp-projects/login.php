<?php
session_start();
# match input to what is in the database and log the user in 
$connection = mysqli_connect("localhost", "root", "root", "accounts_db");
$username = $_REQUEST['username'];
$password = $_REQUEST['password'];
$query = "SELECT * FROM accounts WHERE username='" . $username . "';";
$result = mysqli_query($connection, $query);
// assigns account values for matching
while($row = mysqli_fetch_array($result)){
    $id = $row['id'];
    $user = $row['username'];
    $pass = $row['password'];
} 
// credential matcher
if (isset($user) and isset($pass)) {
    if ($username == $user and $password == $pass){
        echo "logged in successfully";
        $_SESSION['user'] = $user;
        setcookie("PHPSESSID", $user, time()+3600, '/', '',0,0);
    }
}

 ?>
<!DOCTYPE html>
<html style="background:darkseagreen; font-family:Courier, serif;">
    <head>
        <title>Login</title>
    </head>
    <?php include "base.php"; ?>
    <body>
        <form action="login.php" method="post" style="text-align: center; border: double; width:300px; margin-left:600px; margin-top:250px; padding: 10px; background:whitesmoke; font-family:Courier, serif; box-shadow:-5px 5px darkred; font-weight:bolder;">
            <h1 style="text-shadow: -2px 2px darkred;">Login Form</h1><hr><br>
            <label>Username: <input type="text" name="username" style="border:double; padding:5px; box-shadow:-3px 3px darkred; font-family:Courier, serif;"></label><br><br>
            <label>Password: <input type="password" name="password" style="border:double; padding:5px; box-shadow:-3px 3px darkred; font-family:Courier, serif;"></label><br><br><br>
            <input type="submit" value="Login" style="height:30px; box-shadow: -3px 3px darkred; font-family:Courier, serif;"><br>
        </form>
    </body>

</html>
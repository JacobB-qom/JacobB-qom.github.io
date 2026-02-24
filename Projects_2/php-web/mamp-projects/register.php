<?php 
session_start();
# put info into the database
$connection = mysqli_connect("localhost", "root", "root", "accounts_db");
$username = $_REQUEST['username'];
$password = $_REQUEST['password'];
if (isset($username) and isset($password)){
    $query = "INSERT INTO accounts(username, password) VALUES ('$username', '$password');";
    mysqli_query($connection, $query);
}
?>
<!DOCTYPE html>
<html style="background: darkseagreen; font-family:Courier, serif;">
    <head>
        <title>Register</title>
    </head>
    <?php include "base.php"; ?>
    <body>  
        <form action="register.php" method="post" style="text-align: center; border: double; width:300px; margin-left:600px; margin-top:250px; padding: 10px; background:whitesmoke; font-family:Courier, serif; box-shadow:-5px 5px darkred; font-weight:bolder;">
            <h1 style=" text-shadow:-2px 2px darkred;">Registration Form</h1><hr><br>
            <label>Username: <input type="text" name="username" style="border:double; padding:5px; box-shadow:-3px 3px darkred; font-family:Courier, serif;"></label><br><br>
            <label>Password: <input type="password" name="password" style="border:double; padding:5px; box-shadow:-3px 3px darkred; font-family:Courier, serif;"></label><br><br><br>
            <input type="submit" value="Register Account" style="height:30px; box-shadow: -3px 3px darkred; font-family:Courier, serif;"><br>
        </form>
    </body>
</html>
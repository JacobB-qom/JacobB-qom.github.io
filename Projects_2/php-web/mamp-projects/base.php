<!DOCTYPE html>
<html>
    <head>
        <title>Front Page</title>
    </head>
    <header style="text-align:center; font-size:18pt; border-bottom:double; border-color:whitesmoke; ">
        <div style="text-align:left; font-size:12pt; margin:0; padding:10px;">
            <a href="logout.php" style='margin:3px;border:double; color: darkred; box-shadow: -3px 3px darkred; width:140px; padding:3px; background:whitesmoke; text-align:center;font-family:Courier, serif;font-weight:bolder;text-decoration: none;'>Log Out</a> 
            &nbsp&nbsp&nbsp <span style='margin:3px;border:double; box-shadow: -3px 3px darkred; width:200px; padding:3px; background:whitesmoke; text-align:center;font-family:Courier, serif;font-weight:bolder;text-decoration: none;'><?php if (isset($_SESSION['user'])){echo $_SESSION['user'];}else{echo "guest";}; ?></span>
    <br><br>
    <a href="login.php" style='margin:3px;border:double; color: darkred; box-shadow: -3px 3px darkred; width:140px; padding:3px; background:whitesmoke; text-align:center;font-family:Courier, serif;font-weight:bolder;text-decoration: none;'>Log in</a> 
    &nbsp&nbsp&nbsp <a href="register.php" style=' color: darkred;margin:3px;border:double; box-shadow: -3px 3px darkred; width:140px; padding:3px; background:whitesmoke; text-align:center;font-family:Courier, serif;font-weight:bolder;text-decoration: none;'>Register</a> 
    &nbsp&nbsp&nbsp <a href="home.php" style=' color: darkred;text-decoration: none;margin:3px;border:double; box-shadow: -3px 3px darkred; width:140px; padding:3px; background:whitesmoke; text-align:center;font-family:Courier, serif;font-weight:bolder;'>Home</a> 
    &nbsp&nbsp&nbsp <a href="plan.php" style='margin:3px;border:double; color: darkred; box-shadow: -3px 3px darkred; width:140px; padding:3px; background:whitesmoke; text-align:center;font-family:Courier, serif;font-weight:bolder;text-decoration: none;'>Plan</a></div>
    <span style="border:double black; padding:5px; box-shadow: -3px 3px darkred;font-size:24pt; color:darkred; background:whitesmoke; font-family:Courier, serif; font-weight:bolder;">BYOT</span><br><br><span style="border:double black; padding:5px; box-shadow: -3px 3px darkred;font-size:11pt; color:darkred; background:whitesmoke; font-family:Courier, serif; font-weight:bolder;">"Blog Your Own Trip!"</span><br><br></header><br>
    <body>
</html>
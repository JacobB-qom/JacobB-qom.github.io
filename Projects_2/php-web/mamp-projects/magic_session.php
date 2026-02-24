<?php 
session_start();
if (!isset($_SESSION['magic'])){
    $magic = rand(1,100);
    $_SESSION['magic'] = $magic;
    echo $magic;
} else {
    $magic = $_SESSION['magic'];
}
if (isset($_GET['guess'])){
    $guess = $_GET['guess'];
}
echo session_id();
echo session_status();
echo $magic;
echo $guess;
?>
<!DOCTYPE html>
<html>
    <head>
        <title>number guess</title>
    </head>
    <body>
        <h1>magic guess</h1>
        <form action="magic_session.php" method="get">
            <input type="text" name="guess">
            <input type="submit" name="Submit">
        </form>
        <?php
        if ($isset($magic) and isset($guess)){
            if ($magic == $guess){
                echo "correct";
                $_SESSION = []; // clear session
                session_destroy(); // destroy session
                setcookie('PHPSESSID', '', time() - 3600 , '/', '', 0,0); // expire session cookie
            }
            else if ($magic > $guess){
                echo "too high";
            }
            else {
                echo "too low";
            }
        }
        ?>
        
    </body>
</html>
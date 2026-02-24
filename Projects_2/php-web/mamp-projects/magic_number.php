<?php 

if (!isset($_COOKIE['magic']))
{
$magic = rand(1,100);
setcookie('magic', $magic, time() + 3600, '/', '', 0, 0);
}
else{
    $magic = $_COOKIE['magic'];
}

if (isset($_REQUEST['guess'])){
    $guess = $_REQUEST['guess'];
}

?>
<!DOCTYPE html>
<html>
    <head>
        <title>magic number</title>
    </head>
    <body>
        <h1>magic number</h1>
        <p>Guess the number between 1 and 100</p>
        <?php 

if (isset($guess) and isset($magic)){
    if ($guess==$magic){
        echo "<p>correct $magic is the magic number</p>";
        setcookie('magic', '', time() -3600, '/', '', 0, 0);
    }
    else if($guess > $magic){
        echo "<p>$guess is too high</p>";
    }
    else {
        echo "<p>$guess is too low</p>";
    }
}



?>
        <form action="magic_number.php" method="get">
            Number = <input type="number" name="guess" value="50">
            <br>
            <input type="submit" value="Guess">
        </form>
    </body>
</html>

<?php
session_start();


?>

<!DOCTYPE html>

<html>
    <head>
        <title></title>
        <!-- <script>document.write("session ID: " + document.cookie);</script> -->
    </head>
    <body>
        <h1>XSS Practice</h1>
            <form action="xss.php" method="get">
                <input type="text" name="text">
                <br>
                <input type="submit" value="Submit">

            </form>
            <h2>Text: </h2>
                <p>
                <?php 
                if (isset($_GET['text']) and !empty($_GET['text'])){
                    $text = $_GET['text'];
                    echo "<h3>plain</h3>";
                    echo $text;
                    echo "<h3>htmlspecialchars():</h3>";
                    echo htmlspecialchars($text);
                    echo "<h3>strip_tags():</h3>";
                    echo(strip_tags($text));
                    echo "<h3>hrllencode():</h3>";
                    echo urlencode($text);
                }
                ?>
            </p>
    </body>
</html>
<?php
    $color = $_REQUEST['new_color'];
    echo $color;  # returns an rbg hex
    if (isset($color)){
        setcookie("color", $new_color, time()+3600,'/','',0,0);
    }
?>
<!DOCTYPE html>
<html <?php if(isset($color) or isset($_COOKIE['color'])){echo 'style="background:' . $color . ';"';} ?>>
    <head>
        <title>color cookie</title>
    </head>
    <body>
        <form action="fav_color_cookie.php" method="get">
            <label>color: <input type="color" name="new_color"></label>
            <input type="submit" value="Submit">
        </form>
    </body>
</html>
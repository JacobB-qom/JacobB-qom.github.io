<?php
session_start();
$color = $_REQUEST['new_color'];
$_SESSION['color'] = $color;
$clear = 0;
echo $color;
if (isset($color)){
    setcookie("PHPSESSID", $new_color, time()+3600,'/','',0,0);
}
echo session_id();
echo session_status();
?>
<!DOCTYPE html>
<html <?php  if(isset($color) or isset($_SESSION['color'])){echo 'style="background:' . $color . ';"';} ?>>
    <head>
        <title>color session</title>
    </head>
    <body>
        <form action="fav_color_session.php" method="get">
            <label>color: <input type="color" name="new_color"></label>
            <input type="submit" value="Submit">
            
        </form>

    </body>
</html>
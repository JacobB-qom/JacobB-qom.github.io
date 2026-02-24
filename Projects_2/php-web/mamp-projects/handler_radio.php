<!DOCTYPE html>
<?php 

echo "isset() " . isset($_REQUEST["color"]);

$color = "white";
if ($_REQUEST["color"] == "red"){
    $color = "red";
}
else if ($_REQUEST["color"] == "green"){
    $color = "green";
}
else if ($_REQUEST["color"] == "blue"){
    $color = "blue";
}
?>
<html>
    <head>
        <title>color</title>
        <style>
            body{
                background-color: <?php echo $color; ?>
            }
        </style>
    </head>
    <body>
        <h1>the color <?php echo $_REQUEST["color"];?> was chosen </h1>
    </body>
</html>
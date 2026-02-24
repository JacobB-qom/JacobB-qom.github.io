<!DOCTYPE html>

<?php
if (isset($_REQUEST["color"])) {
    if ($_REQUEST["color"] == "red" or
    $_REQUEST["color"] == "blue" or 
    $_REQUEST["color"] == "green"){
        $color = $_REQUEST["color"];
    }
}
else {
    $color = null;
}
?>
<html>
    <head>
        <title>Select Handler</title>
        <style>
            body {
                background: <?php echo $color ?>
            }
        </style>
    </head>
    <body>
        <h1>Color: <?php echo $color; ?></h1>
    </body>
</html>
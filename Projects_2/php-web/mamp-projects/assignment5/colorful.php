<!DOCTYPE html>
<html>
<head>
    <title></title>
</head>
<body>
    <?php
    $color = $_POST['color'];
    if ($_SERVER['REQUEST_METHOD'] == 'POST'){
        echo '<style>';
        echo 'html{ background: ' . $_POST['color'] . '}';
        echo '</style>';
    }
    ?>
    <form method="post" action="colorful.php">
        <label><input type="color" name="color" value="<?php echo $color;?>"></label>
        <input type="submit" value="Submit">
    </form>
</body>
</html>
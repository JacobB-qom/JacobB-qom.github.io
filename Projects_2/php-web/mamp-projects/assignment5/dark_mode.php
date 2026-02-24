<!DOCTYPE html>
<html>
    <head>
        <title>theme</title>
        <?php 
        if ($_SERVER['REQUEST_METHOD'] == 'POST'){
            if (isset($_POST['light']) and $_POST['light'] == 'light mode'){
                echo '<style>';
                echo 'html{ background: white; color:black;}';
                echo '</style>';
            }
            if (isset($_POST['dark']) and $_POST['dark'] == 'dark mode'){
                echo '<style>';
                echo 'html{ background: black; color:white;}';
                echo '</style>';
            }
        } 
        ?>
    </head>
    <body>
        <form action="dark_mode.php" method="post">
            <label>light mode<input type="radio" name="light" value="light mode"></label>
            <label>dark mode<input type="radio" name="dark" value="dark mode"></label>
            <input type="submit" value="Submit">
        </form>
    </body>
</html>
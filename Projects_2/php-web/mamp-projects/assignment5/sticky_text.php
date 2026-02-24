<!DOCTYPE html>
<html>
    <head>
        <title>sticky text</title>
    </head>
    <body>
        <?php
        $first = $_POST['first'];
        $last = $_POST['last'];
        $email = $_POST['email'];
        if ($_SERVER['REQUEST_METHOD'] == 'POST'){
            echo '<h1>' . $_POST['first'] . '<h1>';
            echo '<h1>' . $_POST['last'] . '<h1>';
            echo '<h1>' . $_POST['email'] . '<h1>';
}
        ?>
        
        <form action="sticky_text.php" method="post">
            <label>first name <input type="text" name="first" value="<?php echo $first; ?>"></label>
            <br>
            <label>last name <input type="text" name="last" value="<?php echo $last;?>"></label>
            <br>
            <label>email address <input type="text" name="email" value="<?php echo $email; ?>"></label>
            <br>
            <label><input type="submit" value="Submit"></label>

        </form>
    </body>
</html>
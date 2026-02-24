<!DOCTYPE html>
<html>
    <head><title></title></head>
    <body>
        <?php
        if ($_SERVER['REQUEST_METHOD'] == 'POST'){
            echo "<h1> values from the form";
            echo "<h2>name: " . $_POST['name'] . "<h2>";
            echo "<h2>age: " . $_POST['age'] . "<h2>";
        }
        ?>
        <form action="sticky.php" method="post">
            <p>
                Name: <input type="text" name="name">
                <?php
                if (isset($_POST['name']) and !empty($_POST['name'])){
                    echo $_POST['name'];
                }
                ?>
            </p>
            <p>
                Less than 20: <input type="radio" name="age" value="lt20" <?php if (isset($_POST['age']) and $_POST['age'] == 'lt20') echo("checked 'checked'");?>><br>
                20-30: <input type="radio" name="age" value="20to30"  <?php if (isset($_POST['age']) and $_POST['age'] == 'lt20') echo("checked 'checked'");?>><br>
                over 30: <input type="radio" name="age" value="gt30"  <?php if (isset($_POST['age']) and $_POST['age'] == 'lt20') echo("checked 'checked'");?>><br>
            </p>
            <p>
                <input type="submit" value="Submit">
            </p>

        </form>
    </body>
</html>
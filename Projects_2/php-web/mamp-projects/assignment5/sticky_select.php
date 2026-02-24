<!DOCTYPE html>
<html>
    <head>
        <title></title>
    </head>
    <body>
        <?php
        $font = $_REQUEST['font'];
            if ($_SERVER['REQUEST_METHOD'] == 'POST'){
                    if ($font == 'serif'){
                    echo '<h1 style="font-family:' . "'Times New Roman', serif;" . '">' . 'Hello</h1>';
                    }
                    if ($font == 'mono'){
                    echo '<h1 style="font-family:' . "'Monospace', monospace;" . '">' . 'Hello</h1>';
                    }
                    if ($font == 'sans'){
                    echo '<h1 style="font-family:' . "'Arial', sans-serif;" . '">' .'Hello</h1>';
                    }
            }
        ?>
        <form action="sticky_select.php"  method="post">
            <select>
                <option name="font" value="mono">monospace</option>
                <option name="font" value="serif">serif</option>
                <option name="font" value="sans">sans-serif</option>
            </select>
            <input type="submit" value="Submit">

        </form>
    </body>
</html>
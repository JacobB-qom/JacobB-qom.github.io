<!DOCTYPE html>
<html>
    <head>
        <title>random text</title>
    </head>
    <body>
        <h1>Random Text</h1>
    <?php 
    for ($i = 0; $i < 200; $i++) {
        $random = rand(97, 122);
        echo chr($random);
    }
    ?>
    </body>
</html>
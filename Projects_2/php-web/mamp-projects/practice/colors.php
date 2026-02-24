<!DOCTYPE html>

<html>
    <head>
        <title>colors</title>
        <style>
            body {
                background: <?php 
                    $color = "rgb(";
                    $color .= rand(0,255);
                    $color .= ", ";
                    $color .= rand(0,255);
                    $color .= ", ";
                    $color .= rand(0,255);
                    $color .= ")";
                    echo $color;
                    ?>;
            }
        </style>
    </head>
    <body>
        <h1>random colors</h1>
    </body>
</html>
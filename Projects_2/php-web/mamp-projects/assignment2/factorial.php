<!DOCTYPE html>
<html>
    <head>
        <title>Factorial</title>
    </head>
    <body>
        <?php 
            $in = rand(1,50);
            factorial($in);
            function factorial($n) {
                echo "number: " . $n . "<br>";
                $count = 1;
                $num = 1;
                for($i=1;$i<=$n;$i++) {
                    $count = 1;
                    $num = 1;
                    while ($count <= $i) {
                        $num *= $count;
                        $count++;
                    }
                    echo $i . " : " . $num . "<br>";
                }
            }
        ?>
    </body>
</html>
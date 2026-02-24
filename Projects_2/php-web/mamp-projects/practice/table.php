<!DOCTYPE html>
<html>
<head>
    <title>table</title>
</head>
<body>
<?php
function is_prime($number){
    $result = true;
    for ($divisor = 2; $divisor < $number / 2; $divisor++){
        if ($number % $divisor == 0){
            $result = false;
            break;
        }
    }
}

$max_number = 20;
echo("<table border='1'>");
for ($i = 0; $i <= $max_number; $i++) {
    echo("<tr>");
    echo("<td>");
    echo($i);
    echo("</td>");
    echo("<td>");
    echo(is_prime($i));
    echo("</td>");
    echo("</tr>");
    echo("</table>");
} 

?>
</body>
</html>
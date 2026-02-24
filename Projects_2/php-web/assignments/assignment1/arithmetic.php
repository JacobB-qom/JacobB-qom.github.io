<?php
$operators = "";
$numbers = "";
$nums = [1,2,3,4,5,6,7,8,9,0];
$signs = ['+', '-', '/', '%', '*'];
for ($i = 1; $i < count($argv); $i++) {
   if (in_array($argv[$i], $signs)) {
        $operators .= $argv[$i] . " ";
   } else if (in_array($argv[$i], $nums)) {
        $numbers .= $argv[$i] . " ";
   }
}
$total = 0;
// nested for loop 
 for ($i = 1; $i < count(array($numbers)); $i++){
    switch ($numbers[$i]) {
        case "1":
            $numbers[$i] = 1;
            break;
        case "2":
            $numbers[$i] = 2;
            break;
        case "3":
            $numbers[$i] = 3;
            break;
        case "4":
            $numbers[$i] = 4;
            break;
        case "5":
            $numbers[$i] = 5;
            break;
        case "6":
            $numbers[$i] = 6;
            break;
        case "7":
            $numbers[$i] = 7;
            break;
        case "8":
            $numbers[$i] = 8;
            break;
        case "9":
            $numbers[$i] = 9;
            break;
        case "0":
            $numbers[$i] = 0;
            break;
        }
        echo $numbers[$i];
    for ($j = 1; $j < count(array($operators)); $j++){
        echo $total . "";
        switch ($operators[$j]){
            case "+":
                $total += $numbers[$i];
                break;
            case "-":
                $total -= $numbers[$i];
                break;
            case "*":
                $total *= $numbers[$i];
                break;
            case "/":
                $total /= $numbers[$i];
                break;
            case "%":
                $total %= $numbers[$i];
                break;
        }
    }
}
echo $total;
<?php
for ($i = $argv[1]; $i >= 0; $i--){
    // echo $i;
    if (is_prime($i) == true){
        echo $i;
        echo " ";
    }
}
function is_prime($number){
    $result = true;
    for ($divisor = 2; $divisor < $number / 2; $divisor++){
        if ($number % $divisor == 0){
            $result = false;
            break;
        }
    }
    return $result;
}
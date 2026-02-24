<?php

echo 'hello' . PHP_EOL;

// connect to mysql
$connection = mysqli_connect('localhost', 'root', 'root');

if (mysqli_connect_error() != null){
echo 'connection error? ' . mysqli_connect_error() . PHP_EOL;
}

$query = 'DROP DATABASE IF EXISTS db1';
$result = mysqli_query($connection, $query);
echo 'success? ' . $result . PHP_EOL;

$query = 'CREATE DATABASE db1';
$result = mysqli_query($connection, $query);
echo 'success? ' . $result . PHP_EOL;

$result = mysqli_select_db($connection, 'db1');
echo 'success? ' . $result . PHP_EOL;

// make table
$query = 'CREATE TABLE movies('.'id INT UNSIGNED NOT NULL AUTO_INCREMENT,' . 
                                'title VARCHAR(64) NOT NULL,' . 
                                'year DATE NOT NULL,' . 
                                'length INT UNSIGNED NOT NULL,' .
                                'PRIMARY KEY (id)' .
                                ');';

// submit query to make table to mysql
$result = mysqli_query($connection, $query);
echo 'success? ' . $result . PHP_EOL;

// generate random data function
function random_word($n){
    $word = '';
    for ($i = 0; $i < $n; $i++){
        $word .= chr(rand(97, 122));
    }
    return ucfirst($word);
}

echo random_word(10) . PHP_EOL;
echo random_word(20) . PHP_EOL;

function random_date(){
    $date = '';
    $year = rand(1900, 2025);
    $month = rand(1,12);
    $day = rand(1,28);
    if ($month < 10){
        $month = '0' . $month;
    }
    if ($day < 10){
        $day = '0' . $day;
    }
    $date = $year . '-' . $month . '-' . $day;
    return $date;
}

echo random_date() . PHP_EOL;
echo random_date() . PHP_EOL;
for ($i=0; $i<1000; $i++){
    $title = random_word(32);
    $date = random_date();
    $length = 20;
    $query = "INSERT INTO movies (title, year, length)" . "values ('$title', '$date', '$length')";
    $result = mysqli_query($connection, $query);
    echo 'success? ' . $result . PHP_EOL;
}

$query = 'SELECT * FROM movies WHERE length=15';
$results = mysqli_query($connection, $query);

echo "ID\tTITLE\t\t\t\t\t\t\t\tYEAR\t\t\t\t\t\t\tLENGTH";
while ($row = mysqli_fetch_array($results)){
    echo $row['id'] . '\t' . $row['title'] . '\t' . $row['year'] . $row['length'] . PHP_EOL;
}

// close the connection
mysqli_close($connection);

?>
<?php

$connection = mysqli_connect('localhost', 'root', 'root');
$query = "DROP DATABASE IF EXISTS books_db;";
mysqli_query($connection, $query);
$query = "CREATE DATABASE books_db;";
mysqli_query($connection, $query);
$connection = mysqli_connect('localhost', 'root', 'root', 'books_db');
$query = "DROP TABLE IF EXISTS books;";
mysqli_query($connection, $query);
$query = 'CREATE TABLE books(id INT UNSIGNED NOT NULL AUTO_INCREMENT,' . 
                               'title VARCHAR(32) NOT NULL,' . 
                               'author VARCHAR(32) NOT NULL,' . 
                               'isbn VARCHAR(14) NOT NULL,' .
                               'released_on VARCHAR(4) NOT NULL,' .
                               'PRIMARY KEY (id));';
mysqli_query($connection, $query);
function random_date(){
    $year = rand(1900, 2025);
    return $year;
}

function random_word($n){
    $word = '';
    for ($i = 0; $i < $n; $i++){
        $word .= chr(rand(97, 122));
    }
    return ucfirst($word);
}

for($i = 0; $i < 50; $i++){
    $query = "INSERT INTO books (title, author, isbn, released_on)  VALUES ('" . random_word(10) . "', '" . random_word(5) . " " . random_word(8) . "', '" . random_word(14) . "', '" . random_date() . "');";
    mysqli_query($connection, $query);
}

$query = "SELECT * FROM books WHERE released_on = 2025;";
$results = mysqli_query($connection, $query);
echo "\ntitle\t\tauthor\t\tisbn\t\treleased_on\n";
echo "___________________________________________________________\n";
    while ($row = mysqli_fetch_array($results)){
       echo $row['title'] . "\t" . $row['author'] . "\t" . $row['isbn'] . "\t" . $row['released_on'] . PHP_EOL;
       echo "___________________________________________________________\n\n";
    } 
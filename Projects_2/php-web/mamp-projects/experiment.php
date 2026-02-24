<?php
// store random data in arrays
$n = 100;
$actors = [];
$directors = [];
$movies = [];

function random_word($n){
    $word = '';
    for ($i = 0; $i < $n; $i++){
        $word .= chr(rand(97, 122));
    }
    return ucfirst($word);
}

function random_date(){
    $date = '';
    $year = rand(1900, 2025);
    $month = rand(1,12);
    $day = rand(1,28);
    if ($month < 10){
        $month = "0" . $month;
    }
    if ($day < 10){
        $day = "0" . $day;
    }
    $date = $year . '-' . $month . '-' . $day;
    return $date;
}

// generate actors
for ($i = 0; $i < $n; $i++){
    $name = random_word(20);
    $birthday = random_date();
    $actor = ['name' => $name, 'birthday' => $birthday];
    array_push($actors, $actor);
}
// var_dump($actors);

// generate directors
for ($i = 0; $i < $n; $i++){
    $name = random_word(20);
    $birthday = random_date();
    $director = ['name' => $name, 'birthday' => $birthday];
    array_push($directors, $director);
}
// var_dump($directors);

// generate movies
for ($i = 0; $i < $n; $i++){
    $title = random_word(20);
    $release = random_date();
    $director = rand(0, count($directors) - 1);
    $cast = [];
    for ($j = 0; $j < 10; $j++){
        array_push($cast, rand(0, count($actors) - 1));
    }
    $cast = array_unique($cast);
    $movie = ['title' => $title,'release' => $release,'director' => $director,'cast' => $cast, 'length' => rand(15, 300)];
    array_push($movies, $movie);
}
// var_dump($movies);

$connection = mysqli_connect('localhost', 'root', 'root');
// create databases
$query = 'DROP DATABASE IF EXISTS db1';
$query = 'CREATE DATABASE db1';
$result = mysqli_query($connection, $query);

$query = 'CREATE TABLE movies('.
                                'id INT UNSIGNED NOT NULL AUTO_INCREMENT,' . 
                                'title VARCHAR(64) NOT NULL,' . 
                                'year DATE NOT NULL,' . 
                                'length INT UNSIGNED NOT NULL,' .
                                'PRIMARY KEY (id)' .
                                ');';


$result = mysqli_query($connection, $query);

$query = 'CREATE TABLE actors('.'id INT UNSIGNED NOT NULL AUTO_INCREMENT,' . 
                                'title VARCHAR(64) NOT NULL,' . 
                                'year DATE NOT NULL,' . 
                                'length INT UNSIGNED NOT NULL,' .
                                'PRIMARY KEY (id)' .
                                ');';


$result = mysqli_query($connection, $query);

$query = 'CREATE TABLE directors('.'id INT UNSIGNED NOT NULL AUTO_INCREMENT,' . 
                                'title VARCHAR(64) NOT NULL,' . 
                                'year DATE NOT NULL,' . 
                                'length INT UNSIGNED NOT NULL,' .
                                'PRIMARY KEY (id)' .
                                ');';

$result = mysqli_query($connection, $query);

// create movies_actors table
$query = 'CREATE TABLE movies_actors('.
                                'movie_id INT UNSIGNED NOT NULL AUTO_INCREMENT,' . 
                                'actor_id VARCHAR(64) NOT NULL,' . 
                                'PRIMARY KEY (movie_id, actor_id)' .
                                'FOREIGN KEY (movie_id) REFERENCES movies(id)' .
                                'FOREIGN KEY (actor_id) REFERENCES actors(id)' .
                                ');';

// submit query to make table to mysql
$result = mysqli_query($connection, $query);

// movies_directors table
$query = 'CREATE TABLE movies_actors('.
                                'movie_id INT UNSIGNED NOT NULL AUTO_INCREMENT,' . 
                                'director_id VARCHAR(64) NOT NULL,' . 
                                'PRIMARY KEY (movie_id, director_id)' .
                                'FOREIGN KEY (movie_id) REFERENCES movie(id)' .
                                'FOREIGN KEY (actor_id) REFERENCES directors(id)' .
                                ');';

// submit query to make table to mysql
$result = mysqli_query($connection, $query);

for ($i=0;$i<count($directors);$i++){
    $name = $directors[$i]['name'];
    $birthday = $directors[$i]['birthday'];
    $query = "INSERT INTO directors(name, birthday)" .
            "VALUES  ('$name', '$birthday')";
    $result = mysqli_query($connection, $query);
}

for ($i=0;$i<count($movies);$i++){
    $title = $movies[$i]['title'];
    $release = $movies[$i]['release'];
    $length = $movies[$i]['length'];
    $query = "INSERT INTO (title, release, length)" .
            "VALUES  ('$title', '$release', '$length')";
    $result = mysqli_query($connection, $query);
}

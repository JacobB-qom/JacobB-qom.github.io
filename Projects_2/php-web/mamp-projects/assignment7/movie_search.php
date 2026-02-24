<?php
    $connection = mysqli_connect('localhost', 'root', 'root', 'movies_db');
    $query = "SELECT directors.name AS 'name', movies.title AS 'title', movies.year AS 'year' FROM directors JOIN movies JOIN movies_directors 
    WHERE directors.id = movies_directors.movie_id AND directors.name='" . $argv[1] . " " . $argv[2] . "';";
    $results = mysqli_query($connection, $query);
    echo "name\t\ttitle\t\t\t\tyear\n";
    while ($row = mysqli_fetch_array($results)){
       echo $row['name'] . "\t" . $row['title'] . "\t\t" . $row['year'] . PHP_EOL;
    } 
?>
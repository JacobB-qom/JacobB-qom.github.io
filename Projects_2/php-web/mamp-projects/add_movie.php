<!DOCTYPE html>

<?php
    // check if this page was arrived at using post
    if ($_SERVER['REQUEST_METHOD'] == 'POST'){
        $title = $_REQUEST['title'];
        $year = $_REQUEST['year'];
        echo $title;
        echo $year;

        $connection = mysqli_connect('localhost', 'root', 'root', 'movies_db');
        $query = "INSERT INTO movies (title, year) VALUES ($title, $year)";
        $result = mysqli_query($connection, $query);
        $number = mysqli_affected_rows($connection);
        echo $number;
        

        mysqli_close($connection);
    }
?>
<html>
    <head>
        <title></title>
    </head>
    <body>
        <h1>add movie</h1>
        <form action="add_movie.php" method="post">
            Title: <input type="text" name="title">
            <br>
            Year: <input type="number" min="1900" max="2025" name="year">
            <br>
            <input type="submit" value="Submit">
        </form>
    </body>
</html>
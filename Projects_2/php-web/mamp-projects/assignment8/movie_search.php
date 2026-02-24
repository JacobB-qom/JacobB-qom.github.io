<!DOCTYPE html>
<html>
    <head>
        <title>movie search</title>
        <?php
        $director = $_REQUEST['name'];
        $connection = mysqli_connect('localhost', 'root', 'root', 'movies_db');
        $query = "SELECT title FROM movies join movies_directors.director_id where director='" . $director . "';";
        mysqli_query($connection, $query);
        ?>
        
    </head>
    <body>
        <form method="post" action="movie_search.php">
            <input type="text" name="name">
            <input type="submit" value="Submit">
        </form>
    </body>
</html>
<!DOCTYPE html>
<html>
    <head>
        <title></title>
    </head>
    <body>
        <h1>movies</h1>
        <table width="1">
            <tr>ID</tr>
            <tr>Title</tr>
            <tr>Released</tr>
        <?php
            $connection = mysqli_connect('localhost', 'root', 'root', 'movies_db');
            $query = 'SELECT * FROM movies';
            $results = mysqli_query($connection, $query);

            while($row = mysqli_fetch_array($results)){
                echo '<tr>';
                echo '<td>' . $row['id'] . '</td>';
                echo '<td>' . $row['title'] . '</td>';
                echo '<td>' . $row['released'] . '</td>';
                echo '</tr>';

            }
            mysqli_free_result($results);
            mysqli_close($connection);
        ?>
        </table>
    </body>
</html>
<!DOCTYPE html>
<html>
    <head>
        <title></title>
    </head>
    <body>
        <h1>display states</h1>
        <table width="1">
            <tr>id</tr>&nbsp&nbsp&nbsp&nbsp&nbsp
            <tr>Name</tr>&nbsp&nbsp&nbsp&nbsp&nbsp
            <tr>Code</tr>&nbsp&nbsp&nbsp&nbsp&nbsp
            <tr>Capital</tr>&nbsp&nbsp&nbsp&nbsp&nbsp
            <tr>population</tr>&nbsp&nbsp&nbsp&nbsp&nbsp
            <tr>area</tr>
        <?php
            $connection = mysqli_connect('localhost', 'root', 'root', 'states_db');
            $query = 'SELECT * FROM states';
            $results = mysqli_query($connection, $query);

            while($row = mysqli_fetch_array($results)){
                echo '<tr>';
                echo '<td>' . $row['id'] . '</td>';
                echo '<td>' . $row['name'] . '</td>';
                echo '<td>' . $row['code'] . '</td>';
                echo '<td>' . $row['capital'] . '</td>';
                echo '<td>' . $row['population'] . '</td>';
                echo '<td>' . $row['area'] . '</td>';
                echo '</tr>';
            }
            mysqli_free_result($results);
            mysqli_close($connection);
        ?>
        </table>
    </body>
</html>
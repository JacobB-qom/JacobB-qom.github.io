<!DOCTYPE html>

<html>
    <head>
        <title></title>
    </head>
    <body>
        <h1>XSS Practice</h1>
            <form action="sqli.php" method="get">
                <input type="text" name="text">
                <br>
                <input type="submit" value="Submit">

            </form>
            <h2>Text: </h2>
                <p>
                <?php 
                if (isset($_GET['text']) and !empty($_GET['text'])){
                    $connection = mysqli_connect("localhost", "root", "root", "states_db");
                    
                    $text = $_GET['text'];

                    $query = 'SELECT * FROM states WHERE name="' . $text . '";';
                    echo $query;
                    $output = "<table>";
                    $results = mysqli_query($connection, $query);
                    while ($row = mysqli_fetch_array($results)){
                        for ($i=0; $i < count($row);$i++){

                        }
                        $output .= "<tr>";
                        $output .= "<td>" . $row[$i] . "</td>";
                        $output .= "</tr>";
                    }
                    $output .= "</table>";

                    echo $output;
                    
                }
                ?>
            </p>
    </body>
</html>
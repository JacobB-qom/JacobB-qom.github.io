<?php
        $connection = mysqli_connect('localhost', 'root', 'root', 'states_db');
        $query = "SELECT * FROM states WHERE states.name = '" . $argv[1] . "';";
        $results = mysqli_query($connection, $query);
        echo "id______name________code______capital________population________area \n";
        while ($row = mysqli_fetch_array($results)){
            echo $row['id'] . '______' . $row['name'] . '______' . $row['code'] . '______' . $row['capital'] . '______' .  $row['population'] . '______' . $row['area'] . PHP_EOL;
        }
        ?>

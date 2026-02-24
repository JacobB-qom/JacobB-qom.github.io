<div>
        <?php
            if (!isset($_REQUEST['username']) and !isset($_REQUEST['review'])){
                $query = "INSERT INTO reviews (username, review, state) VALUES ('" . $_REQUEST['name'] . "', '" . $_REQUEST['review'] . "', '". $_REQUEST['state_name'] . "');";
                mysqli_query($connection1, $query);
            }
            $query = "SELECT * FROM reviews WHERE state='" . $_REQUEST['state_name'] . "';";
            $results = mysqli_query($connection1, $query);
            while($row = mysqli_fetch_array($results)){
                echo "<hr>";
                echo $row['username'] . " | ";
                echo $row['review'];
            }
        
        ?>
    </div>
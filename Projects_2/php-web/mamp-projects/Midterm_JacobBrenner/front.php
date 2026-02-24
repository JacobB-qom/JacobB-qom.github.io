<!DOCTYPE html>
<html>
    <head>
        <title>Front Page</title>
        <?php 
            $connection=mysqli_connect("localhost", "root", "root", "states_db");
            $query = "SELECT * FROM states;";
            $results = mysqli_query($connection, $query);
            $serial = $_REQUEST["serial"];
            if (isset($_REQUEST["state_name"])) {
                if ($_REQUEST["state_name"] == "Alabama" or 
                    $_REQUEST["state_name"] == "Alaska" or
                    $_REQUEST["state_name"] == "Arizona" or
                    $_REQUEST["state_name"] == "Arkansas" or
                    $_REQUEST["state_name"] == "California" or
                    $_REQUEST["state_name"] == "Colorado" or
                    $_REQUEST["state_name"] == "Connecticut" or
                    $_REQUEST["state_name"] == "Delaware" or
                    $_REQUEST["state_name"] == "Florida" or
                    $_REQUEST["state_name"] == "Georgia" or
                    $_REQUEST["state_name"] == "Hawaii" or
                    $_REQUEST["state_name"] == "Idaho" or
                    $_REQUEST["state_name"] == "Illinois" or
                    $_REQUEST["state_name"] == "Indiana" or
                    $_REQUEST["state_name"] == "Iowa" or
                    $_REQUEST["state_name"] == "Kansas" or
                    $_REQUEST["state_name"] == "Kentucky" or
                    $_REQUEST["state_name"] == "Louisiana" or
                    $_REQUEST["state_name"] == "Maine" or
                    $_REQUEST["state_name"] == "Maryland" or 
                    $_REQUEST["state_name"] == "Massachusetts" or
                    $_REQUEST["state_name"] == "Michigan" or
                    $_REQUEST["state_name"] == "Minnesota" or
                    $_REQUEST["state_name"] == "Mississippi" or
                    $_REQUEST["state_name"] == "Missouri" or
                    $_REQUEST["state_name"] == "Montana" or
                    $_REQUEST["state_name"] == "Nebraska" or
                    $_REQUEST["state_name"] == "Nevada" or
                    $_REQUEST["state_name"] == "New Hampshire" or
                    $_REQUEST["state_name"] == "New Jersey" or
                    $_REQUEST["state_name"] == "New Mexico" or
                    $_REQUEST["state_name"] == "New York" or
                    $_REQUEST["state_name"] == "North Carolina" or
                    $_REQUEST["state_name"] == "North Dakota" or
                    $_REQUEST["state_name"] == "Ohio" or
                    $_REQUEST["state_name"] == "Oklahoma" or
                    $_REQUEST["state_name"] == "Oregon" or
                    $_REQUEST["state_name"] == "Pennsylvania" or
                    $_REQUEST["state_name"] == "Rhode Island" or
                    $_REQUEST["state_name"] == "South Carolina" or
                    $_REQUEST["state_name"] == "South Dakota" or
                    $_REQUEST["state_name"] == "Tennessee" or
                    $_REQUEST["state_name"] == "Texas" or
                    $_REQUEST["state_name"] == "Utah" or
                    $_REQUEST["state_name"] == "Vermont" or
                    $_REQUEST["state_name"] == "Virginia" or
                    $_REQUEST["state_name"] == "Washington" or
                    $_REQUEST["state_name"] == "West Virginia" or
                    $_REQUEST["state_name"] == "Wisconsin" or
                    $_REQUEST["state_name"] == "Wyoming"){
                        $state = $_REQUEST["state_name"];
                        
                }
                $query = "INSERT INTO plates(state, serial) VALUES ($state, $serial);";
                mysqli_query($connection, $query);
            }
        ?>
    </head>
    <body>
        <form action="motorist.php" method="get">
            <select name="state_name">
                <?php while ($row = mysqli_fetch_array($results)){
                        echo "<option value='" . $row["name"] . "'>" . $row['name'] . "</option>";}?>
            </select>
            <label><input type="text" name="serial"></label>
            <input type="submit" value="Submit">
        </form>
    </body>
</html>
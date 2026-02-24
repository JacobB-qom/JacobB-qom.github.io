<!DOCTYPE html>
<html>
<head>
<title>states menu</title>
<?php 
$connection = mysqli_connect('localhost', 'root', 'root', 'states_db');
    $query =  'SELECT * FROM states;';
    $results =  mysqli_query($connection, $query);
?>
</head>
<body>
    <h1>states menu</h1>
    <form method="post" action="states_menu.php">
        <select>
            <? while($row = mysqli_fetch_array($results)){echo "<option name='state_name'>" . $row["name"] . "</option>";} ?>
        </select>
        <input type="submit" value="Submit">
    </form>
    <?php 
    $query =  'SELECT * FROM states WHERE name= "' . $_REQUEST["state_name"] . '";';
    $results =  mysqli_query($connection, $query);
    while($row = mysqli_fetch_array($results)){
        if ($_REQUEST["state_name"] == $row["name"]){
        echo $row["name"] . $row["code"] . $row["capital"] . $row["population"] . $row["area"]; 
        }
    } 

    ?>
</body>
</html>
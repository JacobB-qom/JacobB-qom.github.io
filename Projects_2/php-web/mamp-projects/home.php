<?php
session_start();
$connection1 = mysqli_connect("localhost", "root", "root", "states_db");
$connection2 = mysqli_connect("localhost", "root", "root", "accounts_db");
$query = "SELECT * FROM states;";
$result_set1 = mysqli_query($connection1, $query);
$query = "SELECT * FROM states;";
$result_set2 = mysqli_query($connection1, $query);
if (isset($_REQUEST['name']) and isset($_REQUEST['review'])){
    $query = "INSERT INTO reviews (username, review, state, date_reviewed) VALUES ('" . $_REQUEST['name'] . "', '" . $_REQUEST['review'] . "', '" . $_REQUEST['state_name'] . "', '" . date("d/m/Y") . "');";
    mysqli_query($connection2, $query);
    $query = "";
}




include "base.php";
?>

<html style="background: darkseagreen; color:darkred; font-weight:bolder; font-family:Courier, serif;">
    <body>
        <form style="text-align:center;">
        <select name="state_name" style="border:double; padding:4px;box-shadow:-3px 3px darkred; font-family:Courier, serif;">
                <?php while($row = mysqli_fetch_array($result_set1)){ echo "<option>" . $row["name"] . "</option>";} ?>
            </select>
            <input type="submit" value="Submit"  style="height:30px; box-shadow: -3px 3px darkred; font-family:Courier, serif;">
        </form>
    <br>
    <div style="text-align: center;">
    <?php 
    $query =  'SELECT * FROM states WHERE name= "' . $_REQUEST['state_name'] . '";';
    $results =  mysqli_query($connection1, $query);
    while($row = mysqli_fetch_array($results)){
        if ($_REQUEST["state_name"] == $row["name"]){
        echo "<span style='border:double; box-shadow: -3px 3px darkred; width:140px; padding:3px; background:whitesmoke; text-align:center;font-family:Courier, serif;'>" . $row["name"] . " | " . $row["code"]  . " | " . $row["capital"]  . " | " . $row["population"]  . " | " . $row["area"]; 
        }
    } 
    ?>
    
    </div>
    <br>
        <form action="home.php" method="post" style="display: block;">
            <input type="text" placeholder="your name" name="name" style="border:double; padding:5px; box-shadow:-3px 3px darkred; font-family:Courier, serif;">
            <select name="state_name" style="border:double; padding:4px;box-shadow:-3px 3px darkred; font-family:Courier, serif;">
                <?php while($row = mysqli_fetch_array($result_set2)){ echo "<option>" . $row["name"] . "</option>";} ?>
            </select><br><br>
            <textarea placeholder="Blog Here" name="review" style="height:200px; width:316px; border:double; box-shadow:-3px 3px darkred; font-family:Courier, serif;"></textarea><br><br>
            <input type="submit" value="Submit" style="height:30px; box-shadow: -3px 3px darkred; font-family:Courier, serif;">
        </form>
        <br><br>
        <div>
        <h1 style="border:double; box-shadow: -3px 3px darkred; width:280px; padding:3px; background:whitesmoke; text-align:center;font-family:Courier, serif;">Previous Blogs</h1>
        <?php
            $query = "SELECT * FROM reviews WHERE state='". $_REQUEST['state_name'] . "';";
            $result_set2 = mysqli_query($connection2, $query);
            while($row = mysqli_fetch_array($result_set2)){
                echo "<br><div style='background:whitesmoke; border:double; padding:10px; font-size:12pt; box-shadow:-3px 3px; black; width:95%; font-family:Courier, serif;>";
                echo  $row['username'] . " | ";
                echo $row['review'] . " | ";
                echo $row['date_reviewed'];
                echo "<br></div><br>";
            }
        ?>
        </div>
    </body>
</html>
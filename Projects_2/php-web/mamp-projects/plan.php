<?php
session_start();
$connection1 = mysqli_connect("localhost", "root", "root", "states_db");
$connection2 = mysqli_connect("localhost", "root", "root", "accounts_db");
$query = "SELECT * FROM states;";
$result_set2 = mysqli_query($connection1, $query);
$query = "SELECT * FROM states;";
$result_set3 = mysqli_query($connection1, $query);

if (isset($_REQUEST['plan_name']) and isset($_REQUEST['origin']) and isset($_REQUEST['destination']) and isset($_REQUEST['departure']) and isset($_REQUEST['return']) and isset($_REQUEST['highlight']) and isset($_REQUEST['cost'])){
    $query = "INSERT INTO plan (plan_username, origin, destination, departure_date, return_date, highlights, posted_date, cost) VALUES ('" . $_REQUEST['plan_name'] . "', '" . $_REQUEST['origin'] . "', '" . $_REQUEST['destination'] . "', '" . $_REQUEST['departure'] . "', '" . $_REQUEST['return'] . "', '" . $_REQUEST['highlight'] . "', '" .  date("d/m/Y") . "', '" . $_REQUEST['cost'] ."');";
    mysqli_query($connection2, $query);
    $query = "";
}




include "base.php";
?>

<html style="background: darkseagreen; color:darkred; font-weight:bolder; font-family:Courier, serif;">
    <body>
    </div>
    <br>
        <form action="plan.php" method="post" style="display: block; color:black;">
            Name: <input type="text" placeholder="your name" name="plan_name" style="border:double; padding:5px;width:152px; box-shadow:-3px 3px darkred; font-family:Courier, serif; margin-bottom:5px;"><br>
            Orig: <select name="origin" style="border:double; padding:4px;box-shadow:-3px 3px darkred;width:168px; font-family:Courier, serif; margin-bottom:5px;">
                <?php while($row = mysqli_fetch_array($result_set2)){ echo "<option>" . $row["name"] . "</option>";} ?>
            </select><br>
            Dest: <select name="destination" style="width:168px;border:double; padding:4px;box-shadow:-3px 3px darkred; font-family:Courier, serif;margin-bottom:5px;">
                <?php while($row = mysqli_fetch_array($result_set3)){ echo "<option>" . $row["name"] . "</option>";} ?>
            </select><br>
            Depa: <input type="text" placeholder="dd/mm/yyyy" name="departure" style="height:30px; box-shadow: -3px 3px darkred; font-family:Courier, serif;margin-bottom:5px;"><br>
            Retu: <input type="text" placeholder="dd/mm/yyyy" name="return" style="height:30px;width:159px; box-shadow: -3px 3px darkred; font-family:Courier, serif;margin-bottom:5px;"><br>
            Cost: <input type="text" placeholder="What will it cost?" name="cost" style="height:30px;width:159px; box-shadow: -3px 3px darkred; font-family:Courier, serif;margin-bottom:5px;"><br>
            <textarea placeholder="What are you looking forward to seeing?" name="highlight" style="height:200px; width:215px; border:double; box-shadow:-3px 3px darkred; font-family:Courier, serif;"></textarea><br>
            <input type="submit" value="Submit" style="height:30px; box-shadow: -3px 3px darkred; font-family:Courier, serif; margin-bottom:5px;"><br>
        </form>
        <br><br>
        <div style="margin-left:575px;">
        <h1 style="border:double; box-shadow: -3px 3px darkred; width:350px; padding:3px; background:whitesmoke; text-align:center;font-family:Courier, serif;">All Planned Trips</h1>
        <?php
            $query = "SELECT * FROM plan;";
            $result_set4 = mysqli_query($connection2, $query);
            while($row = mysqli_fetch_array($result_set4)){
                echo "<br><div style='text-align:center; background:whitesmoke; border:double; padding:10px; font-size:12pt; box-shadow:-3px 3px; black; width: 335px; font-family:Courier, serif;>";
                echo "Entry No: " . $row['plan_id'] . "<br>";
                echo $row['plan_username'] . "<br>";
                echo $row['origin'] . "<br>";
                echo $row['destination'] . "<br>";
                echo $row['departure_date'] . "<br>";
                echo $row['return_date'] . "<br>";
                echo "$" . $row['cost'] . "<br>";
                echo $row['highlights'] . "<br>";
                echo $row['posted_date'];
                echo "<br></div><br>";
            }
        ?>
        </div>
    </body>
</html>
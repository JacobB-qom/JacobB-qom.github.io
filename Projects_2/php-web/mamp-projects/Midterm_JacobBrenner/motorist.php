<!DOCTYPE html>
<html>
    <head>
        <title>motorist page</title>
        <?php
        if ($_SERVER['REQUEST_METHOD' == "POST"]){
        $username = $_REQUEST['name'];
        $subject = $_REQUEST['subject'];
        $review = $_REQUEST['message'];
        $posted = $_REQUEST['date_posted'];
        $query = "INSERT INTO messages (name, subject, message, post_date) VALUES ($username, $subject, $review, $posted);";
        $results = mysqli_query($connection, $query);
        }
        ?>
    </head>
    <body>
    <br>
                Want to leave a review?<br>
                <form name='review' action='motorist.php' method="POST">
                    your name: <input type='text' name='name'><br>
                    subject: <input type='text' name='subject'><br>
                    review: <input type='text' name='message'><br>
                    date: <input type='text' name='date_posted'><br>
                    <input type='submit' value='Submit'>
                  </form><br>
                  <div>Reviews<br>
        <?php 
            $serial = $_REQUEST['serial'];
            $state = $_REQUEST['state_name'];
            echo "Serial Number: ". $serial;
            echo "<br>";
            echo "State: " . $state;
            $query = "SELECT * from messages where f_plate_id";
            while ($row = mysqli_fetch_array($results)){
                echo $row['name'] . $row['subject'] . $row['message'] . $row['posted_on'];
            }
        ?>
        </div>
    </body>
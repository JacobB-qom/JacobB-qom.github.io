
<?php 
$connection = mysqli_connect('localhost', 'root', 'root', 'profiles_db');
$query = "SELECT * FROM profiles;";
$result = mysqli_query($connection, $query);

$names = [];
$emojis = [];
$abouts = [];

while ($row = mysqli_fetch_array($result)){
    array_push($names, $row["name"]);
    array_push($emojis, $row["pic"]);
    array_push($abouts, $row["about"]);
}



$name = $names[$_REQUEST['id']];
$emoji = $emojis[$_REQUEST['id']];
$about = $abouts[$_REQUEST['id']];


include "header.html";
include "footer.html";
?>
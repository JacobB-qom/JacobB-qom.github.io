<?php
ini_set("display_errors", 1);
error_reporting(E_ALL);
if (isset($_GET["text"]) and !empty($_GET["text"])){
    $connection = mysqli_connect("localhost", "root","root", "states_db");
    $text = $_GET["text"];
    $query = "SELECT name FROM states WHERE name LIKE '$text%';";
    $results = mysqli_query($connection, $query);
    $output = '';
    $output .= "<ul>";
    while ($row = mysqli_fetch_array($results)){
        $output .= "<li>" . $row["name"] . "</li>";
    }
    $output .= "</ul>";
    echo $output;
}
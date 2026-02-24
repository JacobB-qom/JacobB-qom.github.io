<?php
echo("You entered: " . $_REQUEST["message"]);

// connect to mysql
$connection = mysqli_connect('localhost', 'root', 'root');

echo('connection error? ' . mysqli_connect_error() . PHP_EOL);

// close the connection
mysqli_close($connection);



?>
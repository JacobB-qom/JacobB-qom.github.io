<html>
<head>
    <title>message book</title>
    <?php
    $connection = mysqli_connect('localhost', 'root', 'root', 'message_db');
    $query = "INSERT INTO messages(author, message, posted_on) VALUES ('" . $_POST["author"] . "', '" . $_POST["message"] . "', '" . $_POST["posted"] . "');";
    $results = mysqli_query($connection, $query);
    
    ?>
</head>
<body>
    <form method="post" action="message_book.php">
        Name: <input type="text" name="author">
        Message: <input type="text" name="message">
        Date: <input type="text" name="posted">
        <input type="submit" value="Submit">
    </form>
    <div>
        <?php 
        $query = "SELECT * FROM messages;";
        $results = mysqli_query($connection, $query);
        while ($row = mysqli_fetch_array($results)){
        echo $row['author'] . "\t" . $row['message'] . "\t\t" . $row['posted_on'] . "\n" . PHP_EOL;}?>
    </div>
</body>
</html>
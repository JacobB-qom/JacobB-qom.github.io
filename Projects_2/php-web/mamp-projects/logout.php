<?php
session_start();
$_SESSION = [];
session_destroy();
setcookie('PHPSESSID', '', time()-360, '/', '', 0, 0);
?>
<a href="login.php">Logged Out</a>
<?php 
$names = ['friend1' => 'Sally',
                    'friend2' => 'Sam',
                    'friend3' => 'Jack',
                    'friend4' => 'Ryan',
                    'friend5' => 'John'
                    ,'friend6' => 'Jacob'];

$emojis = ['friend1' => "✅",
            "friend2" => "✨",
            "friend3" => "⭐",
            "friend4" => "🎉",
            "friend5" => "✨",
            "friend6" => "✅"];
           
$abouts = ['friend1' => "this is Sally",
            "friend2" => "this is Sam",
            "friend3" => "this is Jack",
            "friend4" => "this is Ryan",
            "friend5" => "this is John",
            "friend6" => "this is Jacob"];

$name = $names[$_REQUEST['id']];
$emoji = $emojis[$_REQUEST['id']];
$about = $abouts[$_REQUEST['id']];

if (isset($_REQUEST['emoji']) and array_key_exists($_REQUEST['emoji'], $emojis)) {
    $emoji = $_REQUEST['emoji'];
}
if (isset($_REQUEST['name']) and array_key_exists($_REQUEST['name'], $names)) {
    $name = $_REQUEST['name'];
}
if (isset($_REQUEST['about']) and array_key_exists($_REQUEST['about'], $abouts)) {
    $about = $_REQUEST['about'];
}

include "header.html";
include "footer.html";

?>
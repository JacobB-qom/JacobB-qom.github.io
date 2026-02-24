<?php 
$page_titles = ['home' => 'Home',
                    'about' => 'About',
                    'projects' => 'Projects',
                    'contact' => 'Contact'];

$contents = ['home' => "hi",
            "about" => "my name is jacob",
            "projects" => "this is my project",
            "contact" => "this is my phone number"];
if (isset($_REQUEST['page']) and array_key_exists($_REQUEST['page'], $page_titles)) {
    $page_title = $_REQUEST['page'];
} else{
    $page_title = 'Webpage';
    $content = "Sorry this is not a valid page";
}

include "header.html";
include "footer.html";

?>
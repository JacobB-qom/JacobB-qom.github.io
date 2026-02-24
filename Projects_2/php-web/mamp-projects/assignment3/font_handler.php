<?php
$font = $_REQUEST['font'];
$change;
if ($_REQUEST['font'] == "serif") {
    echo '<span style="font-family: Times New Roman, serif;"> hello </span>';
}
else if ($_REQUEST['font'] == "sans-serif") {
    echo '<span style="font-family: Arial, sans-serif;"> hello </span>';
}
else if ($_REQUEST['font'] == "monospace") {
echo '<span style="font-family: monospace, monospace;"> hello </span>';
}


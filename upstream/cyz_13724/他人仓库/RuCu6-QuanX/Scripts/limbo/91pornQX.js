// 引用地址 https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/limbopro/Adguard/surge_91porn.js

let eleOne = "<head>";
let newStyle =
  '<head><link rel="stylesheet" href="https://gitlab.com/RuCu6/QuanX/-/raw/main/Css/91porn.css" type="text/css">';
var eleTwo = "</body>";
var newJavaScript =
  '<script type="text/javascript"  async="async" src="https://gitlab.com/RuCu6/QuanX/-/raw/main/Scripts/limbo/91porn.js"></script></body>';
let body = $response.body.replace(eleOne, newStyle).replace(eleTwo, newJavaScript);
$done({ body });











































































// Adding a dummy sgmodule commit(29)
// Adding a dummy plugin commit(27)
// Adding a dummy stoverride commit(24)

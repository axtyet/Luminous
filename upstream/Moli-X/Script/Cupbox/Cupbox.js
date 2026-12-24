
/***********************************
[rewrite_local]
# 茶杯狐
^https?:/\/cupfox\.app(\/?$|\/([?]|search).*$) url script-response-body https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/Moli-X/Script/Cupbox/Cupbox.js

[mitm]
hostname= cupfox.app
***********************************/











var body = $response.body
    .replace(/<head>/, '<head><link rel="stylesheet" href="https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/Moli-X/Script/Cupbox/Cupbox.css" type="text/css">');
$done({ body });

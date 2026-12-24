/*
VUE Vlog 解锁高级功能 (需登录)

***************************
QuantumultX:

[rewrite_local]
^https:\/\/api\.vuevideo\.net\/api\/v1\/(users\/.+\/profile|subtitle\/prepare) url script-response-body https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/NobyDa/Surge/JS/VUE.js

[mitm]
hostname = api.vuevideo.net

***************************
Surge4 or Loon:

[Script]
http-response https:\/\/api\.vuevideo\.net\/api\/v1\/(users\/.+\/profile|subtitle\/prepare) requires-body=1,max-size=0,script-path=https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/NobyDa/Surge/JS/VUE.js

[MITM]
hostname = api.vuevideo.net

**************************/
var body = $response.body
    .replace(/\"isPremium\":false/, "\"isPremium\":true")
    .replace(/\"valid\":false/, "\"valid\":true");
$done({ body });











































































// Adding a dummy sgmodule commit(29)
// Adding a dummy plugin commit(27)
// Adding a dummy stoverride commit(24)

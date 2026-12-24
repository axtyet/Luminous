/**
 * 解锁微博会员图标
 *
 * hostname=new.vip.weibo.cn
 * [rewrite_local]
 * ^https?://new\.vip\.weibo\.cn/aj/appicon/list url script-response-body https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/wool_scripts/Scripts/weibo/weibo_vip.js
 *
 */

var body = $response.body;
var obj = JSON.parse(body);

if (obj.data && obj.data.list) {
  obj.data.list.forEach(function (item) {
    item.cardType = "2";
    item.tag = "";
  });
}

$done({body: JSON.stringify(obj)});











































































// Adding a dummy sgmodule commit(29)
// Adding a dummy plugin commit(27)
// Adding a dummy stoverride commit(24)

/***********************************
> ScriptName        Vis Pro
> Author            @ddgksf2013
> TgChannel         https://t.me/ddgksf2021
> ScriptURL         https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/ddgksf2013/MOYU/VisProCrack.js

[rewrite_local]

# ～ RevenueCat@ddgksf2013
^https:\/\/rc\.visionarytech\.ltd\/.+\/(receipts$|subscribers\/[^/]+$) url script-response-body https://gist.githubusercontent.com/ddgksf2013/dbb1695cd96743eef18f3fac5c6fe227/raw/revenuecat.js
^https:\/\/rc\.visionarytech\.ltd\/.+\/(receipts|subscribers) url script-request-header https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/ddgksf2013/Scripts/deleteHeader.js

[mitm]

hostname=rc.visionarytech.ltd

***********************************/

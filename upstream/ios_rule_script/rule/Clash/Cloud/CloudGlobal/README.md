# 🧸 全球云计算

## 前言

![](https://shields.io/badge/-移除重复规则-ff69b4) ![](https://shields.io/badge/-DOMAIN与DOMAIN--SUFFIX合并-green) ![](https://shields.io/badge/-DOMAIN--SUFFIX间合并-critical) ![](https://shields.io/badge/-DOMAIN与DOMAIN--KEYWORD合并-9cf) ![](https://shields.io/badge/-DOMAIN--SUFFIX与DOMAIN--KEYWORD合并-blue) ![](https://shields.io/badge/-IP--CIDR(6)合并-blueviolet) 

全球云计算规则由《RULE GENERATOR 规则生成器》自动生成。

分流规则是互联网公共服务的域名和IP地址汇总，所有数据均收集自互联网公开信息，不代表我们支持或使用这些服务。

请通过【中华人民共和国 People's Republic of China】合法的互联网出入口信道访问规则中的地址，并确保在使用过程中符合相关法律法规。

## 规则统计

最后更新时间：2025-06-06 09:18:52

各类型规则统计：
| 类型 | 数量(条)  | 
| ---- | ----  |
| DOMAIN-SUFFIX | 19  | 
| IP-CIDR | 1983  | 
| IP-CIDR6 | 859  | 
| TOTAL | 2861  | 


## Clash 

#### 使用说明
- CloudGlobal.yaml，请使用 behavior: "classical"。
- CloudGlobal_Resolve.yaml，请使用 behavior: "classical"。
- CloudGlobal_Classical.yaml，请使用 behavior: "classical"。
- CloudGlobal_IP.yaml，请使用 behavior: "ipcidr"。
- CloudGlobal_IP_No_IPv6.yaml，请使用 behavior: "ipcidr"。

#### 配置建议
- CloudGlobal_Classical.yaml 单独使用。
- CloudGlobal.yaml、CloudGlobal_IP.yaml 共同使用。
- CloudGlobal_Resolve.yaml、CloudGlobal_IP.yaml 共同使用。

#### 规则链接
**MASTER分支 (每日更新)**

https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/ios_rule_script/rule/Clash/Cloud/CloudGlobal/CloudGlobal.yaml

https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/ios_rule_script/rule/Clash/Cloud/CloudGlobal/CloudGlobal_IP.yaml

https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/ios_rule_script/rule/Clash/Cloud/CloudGlobal/CloudGlobal_Classical.yaml

https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/ios_rule_script/rule/Clash/Cloud/CloudGlobal/CloudGlobal_IP.txt

**MASTER分支 CDN (每日更新)**

https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/ios_rule_script/rule/Clash/Cloud/CloudGlobal/CloudGlobal.yaml

https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/ios_rule_script/rule/Clash/Cloud/CloudGlobal/CloudGlobal_IP.yaml

https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/ios_rule_script/rule/Clash/Cloud/CloudGlobal/CloudGlobal_Classical.yaml

https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/ios_rule_script/rule/Clash/Cloud/CloudGlobal/CloudGlobal_IP.txt

**MASTER分支 GHProxy (每日更新)**

https://ghproxy.com/https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/ios_rule_script/rule/Clash/Cloud/CloudGlobal/CloudGlobal.yaml

https://ghproxy.com/https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/ios_rule_script/rule/Clash/Cloud/CloudGlobal/CloudGlobal_IP.yaml

https://ghproxy.com/https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/ios_rule_script/rule/Clash/Cloud/CloudGlobal/CloudGlobal_Classical.yaml

https://ghproxy.com/https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/ios_rule_script/rule/Clash/Cloud/CloudGlobal/CloudGlobal_IP.txt

**RELEASE分支 (不定时更新)**

https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/release/rule/Clash/Cloud/CloudGlobal/CloudGlobal.yaml

https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/release/rule/Clash/Cloud/CloudGlobal/CloudGlobal_IP.yaml

https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/release/rule/Clash/Cloud/CloudGlobal/CloudGlobal_Classical.yaml

https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/release/rule/Clash/Cloud/CloudGlobal/CloudGlobal_IP.txt

**RELEASE分支CDN (不定时更新)**

https://cdn.jsdelivr.net/gh/blackmatrix7/ios_rule_script@release/rule/Clash/Cloud/CloudGlobal/CloudGlobal.yaml

https://cdn.jsdelivr.net/gh/blackmatrix7/ios_rule_script@release/rule/Clash/Cloud/CloudGlobal/CloudGlobal_IP.yaml

https://cdn.jsdelivr.net/gh/blackmatrix7/ios_rule_script@release/rule/Clash/Cloud/CloudGlobal/CloudGlobal_Classical.yaml

https://cdn.jsdelivr.net/gh/blackmatrix7/ios_rule_script@release/rule/Clash/Cloud/CloudGlobal/CloudGlobal_IP.txt

**RELEASE分支 GHProxy (不定时更新)**

https://ghproxy.com/https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/release/rule/Clash/Cloud/CloudGlobal/CloudGlobal.yaml

https://ghproxy.com/https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/release/rule/Clash/Cloud/CloudGlobal/CloudGlobal_IP.yaml

https://ghproxy.com/https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/release/rule/Clash/Cloud/CloudGlobal/CloudGlobal_Classical.yaml

https://ghproxy.com/https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/release/rule/Clash/Cloud/CloudGlobal/CloudGlobal_IP.txt

## 子规则/排除规则

当前分流规则，已包含以下子规则，除非特殊需求否则不建议重复引用：
| 子规则  |  |  | 
| ---- | ---- | ----  |
| AkamaiCloud | AmazonCloud | HiNet  | 


## 数据来源

《全球云计算》的数据来自以下链接，如与本项目的《全球云计算》规则混合使用，可能会造成规则大量重复。

- https://raw.githubusercontent.com/LM-Firefly/Rules/master/CCC-Global/Akamai.list
- https://raw.githubusercontent.com/LM-Firefly/Rules/master/CCC-Global/Amazon.list
- https://raw.githubusercontent.com/LM-Firefly/Rules/master/CCC-Global/HiNet.list
- https://raw.githubusercontent.com/LM-Firefly/Rules/master/CCC-Global.list


感谢以上规则作者的辛勤付出（排名不分先后）。

## 最后

### 感谢

[@fiiir](https://github.com/fiiir) [@Tartarus2014](https://github.com/Tartarus2014) [@zjcfynn](https://github.com/zjcfynn) [@chenyiping1995](https://github.com/chenyiping1995) [@vhdj](https://github.com/vhdj)

提供规则数据源及改进建议。

### 其他

请不要对外宣传本项目。
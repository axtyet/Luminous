# Luminous

Script 收集：上游仓库镜像，每小时自动同步。脚本内引用链接已统一改写指向本仓库镜像。

## 目录结构

| 路径 | 内容 |
|---|---|
| `upstream/<作者>/` | 上游仓库镜像（见下表） |
| `lists/` | 规则列表（`Adblock.list`） |
| `.github/scripts/` | 同步与链接改写脚本 |

引用格式：`https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/<作者>/<路径>`

## 同步中的上游（每小时）

| 镜像目录 | 上游仓库 |
|---|---|
| `upstream/ACL4SSR` | [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) |
| `upstream/BiliUniverse` | BiliUniverse 的 Global / Universe / Enhanced / Roaming / BoxJs / ADBlock |
| `upstream/Cats-Team` | [Cats-Team/AdRules](https://github.com/Cats-Team/AdRules) |
| `upstream/DualSubs` | DualSubs 的 YouTube / Universal / BoxJs |
| `upstream/Fokit` | [FoKit/Scripts](https://github.com/FoKit/Scripts) |
| `upstream/KOP-XIAO` | [KOP-XIAO/QuantumultX](https://github.com/KOP-XIAO/QuantumultX) |
| `upstream/Kelee` | [fkingikelee/fkikelee](https://github.com/fkingikelee/fkikelee) |
| `upstream/Maasea` | [Maasea/sgmodule](https://github.com/Maasea/sgmodule) |
| `upstream/Moli-X` | [Moli-X/Resources](https://github.com/Moli-X/Resources) |
| `upstream/NobyDa` | [NobyDa/Script](https://github.com/NobyDa/Script) |
| `upstream/Peng-YM` | [Peng-YM/QuanX](https://github.com/Peng-YM/QuanX) |
| `upstream/Repcz` | [Repcz/Tool](https://github.com/Repcz/Tool) |
| `upstream/VirgilClyne` | [VirgilClyne/iRingo](https://github.com/VirgilClyne/iRingo) |
| `upstream/app2smile` | [app2smile/rules](https://github.com/app2smile/rules) |
| `upstream/chavyleung` | [chavyleung/scripts](https://github.com/chavyleung/scripts) |
| `upstream/chxm1023` | chxm1023 的 Rewrite / Advertising / Script_X |
| `upstream/ddgksf2013` | ddgksf2013 的 Rewrite / Scripts / Filter / Profile |
| `upstream/evilbutcher` | [evilbutcher/QuantumultX](https://github.com/evilbutcher/QuantumultX) |
| `upstream/ios_rule_script` | [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) |
| `upstream/limbopro` | [limbopro/Adblock4limbo](https://github.com/limbopro/Adblock4limbo) |
| `upstream/wool_scripts` | [fmz200/wool_scripts](https://github.com/fmz200/wool_scripts) |
| `upstream/yqc007` | [yqc007/QuantumultX](https://github.com/yqc007/QuantumultX) |
| `upstream/zqzess` | [zqzess/rule_for_quantumultX](https://github.com/zqzess/rule_for_quantumultX) |

## 已停更的镜像（保留，不再同步）

`upstream/DivineEngine`、`upstream/Guding88`、`upstream/KeLee`、`upstream/Keywos`、`upstream/RuCu6`、`upstream/Yu9191`、`upstream/cyz_13724`、`upstream/deezertidal`、`upstream/sooyaabo`

## 说明

- 本仓库为上游内容的镜像收集，版权归各上游作者所有，使用请遵循上游仓库的许可与说明。
- 同步由 `.github/workflows/Sync_Clone.yml` 每小时执行，逻辑在 `.github/scripts/sync_upstream.py`，链接改写规则在 `.github/scripts/rewrite_refs.py`。

"""Rewrite script reference links to point at the axtyet/Luminous mirror."""
import os

# (upstream owner/repo, branch, mirror path under upstream/)
MAPPINGS = [
    ("chxm1023/Rewrite", "main", "chxm1023/Rewrite"),
    ("chxm1023/Advertising", "main", "chxm1023/Advertising"),
    ("chxm1023/Script_X", "main", "chxm1023/Script_X"),
    ("yqc007/QuantumultX", "master", "yqc007"),
    ("Peng-YM/QuanX", "master", "Peng-YM"),
    ("NobyDa/Script", "master", "NobyDa"),
    ("fmz200/wool_scripts", "main", "wool_scripts"),
    ("zqzess/rule_for_quantumultX", "master", "zqzess"),
    ("ACL4SSR/ACL4SSR", "master", "ACL4SSR"),
    ("VirgilClyne/iRingo", "main", "VirgilClyne"),
    ("BiliUniverse/Global", "main", "BiliUniverse/Global"),
    ("BiliUniverse/Universe", "main", "BiliUniverse/Universe"),
    ("BiliUniverse/Enhanced", "main", "BiliUniverse/Enhanced"),
    ("BiliUniverse/Roaming", "main", "BiliUniverse/Roaming"),
    ("BiliUniverse/BoxJs", "main", "BiliUniverse/BoxJs"),
    ("BiliUniverse/ADBlock", "main", "BiliUniverse/ADBlock"),
    ("KOP-XIAO/QuantumultX", "master", "KOP-XIAO"),
    ("chavyleung/scripts", "master", "chavyleung"),
    ("FoKit/Scripts", "main", "Fokit"),
    ("ddgksf2013/Rewrite", "master", "ddgksf2013/Rewrite"),
    ("ddgksf2013/Scripts", "master", "ddgksf2013/Scripts"),
    ("ddgksf2013/Filter", "master", "ddgksf2013/Filter"),
    ("ddgksf2013/Profile", "master", "ddgksf2013/Profile"),
    ("evilbutcher/QuantumultX", "main", "evilbutcher"),
    ("blackmatrix7/ios_rule_script", "master", "ios_rule_script"),
    ("limbopro/Adblock4limbo", "main", "limbopro"),
    ("app2smile/rules", "master", "app2smile"),
    ("Repcz/Tool", "main", "Repcz"),
    ("Cats-Team/AdRules", "main", "Cats-Team"),
    ("Moli-X/Resources", "main", "Moli-X"),
    ("Maasea/sgmodule", "master", "Maasea"),
    ("DualSubs/YouTube", "main", "DualSubs/YouTube"),
    ("DualSubs/Universal", "main", "DualSubs/Universal"),
    ("DualSubs/BoxJs", "main", "DualSubs/BoxJS"),
    ("fkingikelee/fkikelee", "main", "Kelee"),
]

AUTHORS = [
    "ACL4SSR", "BiliUniverse", "Cats-Team", "DivineEngine", "DualSubs",
    "Fokit", "Guding88", "KOP-XIAO", "KeLee", "Kelee", "Keywos", "Maasea", "Moli-X",
    "NobyDa", "Peng-YM", "Repcz", "RuCu6", "VirgilClyne", "Yu9191",
    "app2smile", "chavyleung", "chxm1023", "cyz_13724", "ddgksf2013",
    "deezertidal", "evilbutcher", "ios_rule_script", "limbopro",
    "sooyaabo", "wool_scripts", "yqc007", "zqzess",
]

MIRROR = "raw.githubusercontent.com/axtyet/Luminous/main/upstream"

def build_subs():
    subs = []
    # old Luminous / Quan-X root paths -> upstream/
    for a in AUTHORS:
        for repo in ("Luminous", "Quan-X"):
            for kind in ("main/", "blob/main/", "tree/main/"):
                subs.append((f"axtyet/{repo}/{kind}{a}/",
                             f"axtyet/Luminous/{kind}upstream/{a}/"))
                subs.append((f"axtyet/{repo}/{kind}{a}",
                             f"axtyet/Luminous/{kind}upstream/{a}"))
    subs.append(("axtyet/Luminous/main/Adblock.list",
                 "axtyet/Luminous/main/lists/Adblock.list"))
    # upstream links -> Luminous mirror
    for repo, branch, target in MAPPINGS:
        for b in {branch, "main", "master"}:
            subs.append((f"raw.githubusercontent.com/{repo}/{b}/",
                         f"{MIRROR}/{target}/"))
            subs.append((f"github.com/{repo}/raw/{b}/",
                         f"{MIRROR}/{target}/"))
            subs.append((f"github.com/{repo}/blob/{b}/",
                         f"{MIRROR}/{target}/"))
            for cdn in ("cdn.jsdelivr.net", "fastly.jsdelivr.net",
                        "gcore.jsdelivr.net", "testingcf.jsdelivr.net"):
                subs.append((f"{cdn}/gh/{repo}@{b}/",
                             f"{MIRROR}/{target}/"))
                subs.append((f"{cdn}/gh/{repo}/",
                             f"{MIRROR}/{target}/"))
    # longest first so specific paths win
    subs.sort(key=lambda x: -len(x[0]))
    return subs

SUBS = build_subs()

def rewrite_text(text):
    for a, b in SUBS:
        if a in text:
            text = text.replace(a, b)
    return text

def rewrite_tree(root="."):
    changed = 0
    for dirpath, dirs, files in os.walk(root):
        rel = os.path.relpath(dirpath, root)
        if ".git" in dirs:
            dirs.remove(".git")
        if rel == ".github" and "workflows" in dirs:
            dirs.remove("workflows")
        for fn in files:
            path = os.path.join(dirpath, fn)
            if os.path.islink(path):
                continue
            try:
                if os.path.getsize(path) > 20_000_000:
                    continue
                data = open(path, "rb").read()
                if b"\x00" in data[:8192]:
                    continue
                text = data.decode("utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            new = rewrite_text(text)
            if new != text:
                open(path, "w", encoding="utf-8", newline="").write(new)
                changed += 1
    return changed

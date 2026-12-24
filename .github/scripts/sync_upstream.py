"""Sync upstream mirrors into upstream/ and rewrite reference links.

Run by .github/workflows/Sync_Clone.yml from the repository root.
"""
import os, shutil, subprocess, sys, tempfile
sys.path.insert(0, os.path.join(os.getcwd(), ".github", "scripts"))
from rewrite_refs import MAPPINGS, rewrite_tree

# wiki mirrors: (upstream repo, target under upstream/)
WIKIS = [
    ("VirgilClyne/iRingo.wiki", "VirgilClyne/WiKi"),
    ("BiliUniverse/Universe.wiki", "BiliUniverse/Wiki"),
    ("DualSubs/YouTube.wiki", "DualSubs/WiKi-YouTube"),
    ("DualSubs/Universal.wiki", "DualSubs/WiKi-Universal"),
]

def sync(repo, branch, target):
    dest = os.path.join("upstream", target)
    with tempfile.TemporaryDirectory() as tmp:
        clone = os.path.join(tmp, "clone")
        cmd = ["git", "clone", "--depth", "1", "-q"]
        if branch:
            cmd += ["-b", branch]
        cmd += [f"https://github.com/{repo}.git", clone]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            print(f"WARN clone failed {repo}: {r.stderr.strip()[:200]}")
            return False
        # preserve nested mirror subdirs (e.g. VirgilClyne/WiKi) handled by
        # syncing wikis after their parent; here replace target exactly so
        # files deleted upstream also disappear from the mirror.
        if os.path.isdir(dest):
            shutil.rmtree(dest)
        shutil.copytree(clone, dest,
                        ignore=shutil.ignore_patterns(".git"))
        print("synced", repo, "->", dest)
        return True

def main():
    ok = fail = 0
    for repo, branch, target in MAPPINGS:
        if sync(repo, branch, target):
            ok += 1
        else:
            fail += 1
    for repo, target in WIKIS:
        if sync(repo, None, target):
            ok += 1
        else:
            fail += 1
    # legacy merged wiki dir, replaced by split WiKi-* dirs
    legacy = os.path.join("upstream", "DualSubs", "WiKi")
    if os.path.isdir(legacy):
        shutil.rmtree(legacy)
        print("removed legacy", legacy)
    changed = rewrite_tree("upstream")
    print(f"done: {ok} synced, {fail} failed, {changed} files rewritten")
    # partial failures must not block committing the rest
    return 0 if ok > 0 else 1

if __name__ == "__main__":
    sys.exit(main())

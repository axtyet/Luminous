"""One-time Luminous layout restructure. Run by restructure-once workflow."""
import os, subprocess, sys
sys.path.insert(0, os.path.join(os.getcwd(), ".github", "scripts"))
from rewrite_refs import AUTHORS, rewrite_tree

def mv(src, dst):
    if os.path.exists(src):
        os.makedirs(os.path.dirname(dst) or ".", exist_ok=True)
        subprocess.run(["git", "mv", src, dst], check=True)
        print("mv", src, "->", dst)

if os.path.isdir("upstream") and not os.path.isdir("chxm1023"):
    print("already restructured")
    sys.exit(0)

os.makedirs("upstream", exist_ok=True)
for a in AUTHORS:
    mv(a, f"upstream/{a}")
mv("Adblock.list", "lists/Adblock.list")

changed = rewrite_tree(".")
print("files with reference updates:", changed)

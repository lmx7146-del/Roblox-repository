"""Finds things that should not be published: asset or place ids, user folders, emails, keys, game files.
python check_private.py [folder]     exit code 1 if anything is found"""
import os, re, sys

RULES = {
    "long id": re.compile(r"(?<![\w.])\d{9,}(?![\w.])"),
    "user folder": re.compile(r"[A-Za-z]:[\\/]+Users[\\/]+\w+|/(?:home|Users)/\w+"),
    "email": re.compile(r"[\w.+-]+@[\w-]+\.[a-z]{2,}", re.I),
    "key or cookie": re.compile(r"_\|WARNING:-DO-NOT-SHARE|gh[pousr]_\w{20,}|github_pat_\w{20,}|sk-[\w-]{20,}|BEGIN [A-Z ]*PRIVATE KEY"),
}
GAME_FILES = (".rbxl", ".rbxlx", ".rbxm", ".rbxmx", ".blend", ".glb", ".fbx", ".obj")


def scan(text):
    return [(n, name) for n, line in enumerate(text.splitlines(), 1) for name, rule in RULES.items() if rule.search(line)]


def main(root):
    found = 0
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d != ".git"]
        for file in files:
            path = os.path.join(folder, file)
            if file.lower().endswith(GAME_FILES):
                hits = [(0, "game file")]
            else:
                with open(path, encoding="utf-8", errors="replace") as f:
                    hits = scan(f.read())
            for line, name in hits:
                print(f"{path}:{line}: {name}")
            found += len(hits)
    print("nothing found" if not found else f"{found} to review")
    return 1 if found else 0


if __name__ == "__main__":
    assert scan("id " + "1" * 12) and scan("a" + "@" + "b.com") and not scan("0.123456789012 and 2026")
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))

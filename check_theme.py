from pathlib import Path
import re
import sys

try:
    css = Path(__file__).with_name("theme.css").read_text(encoding="utf-8")
    values = {}
    for name in ("light-surface", "dark-surface", "ink-surface"):
        match = re.search(r"--" + name + r":\s*(#[0-9a-fA-F]{6})\b", css)
        if not match:
            raise ValueError("missing " + name)
        values[name] = match[1].lower()
    rule = r'html\[data-theme="dark"\]\s*\{\s*background:\s*var\(--(light-surface|dark-surface|ink-surface)\)'
    match = re.search(rule, css)
    if not match:
        raise ValueError("dark background rule changed")
    background = values[match[1]]
except (OSError, ValueError) as error:
    print("SKIP:", error)
    sys.exit(125)

if background == values["light-surface"]:
    print("FAIL: the dark background resolves to the light surface")
    sys.exit(1)
if background != values["ink-surface"]:
    print("SKIP: unexpected background", background)
    sys.exit(125)
print("PASS: the dark background resolves to the ink surface")

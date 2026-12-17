"""WCAG 2.x contrast check for design/tokens.css.

Usage: python3 design/check_contrast.py   (exit code 1 if any pair fails)

Pairs below are the combinations actually used in kit.html and screens/*.html.
Text pairs need 4.5:1 (normal text), non-text UI pairs (outlines, focus ring,
icons) need 3:1 (WCAG 1.4.3, 1.4.11, 2.4.13).
"""
import pathlib
import re
import sys

CSS = pathlib.Path(__file__).with_name("tokens.css").read_text(encoding="utf-8")
RAW = dict(re.findall(r"(--[a-z0-9-]+):\s*([^;]+);", CSS))


def resolve(name: str) -> str:
    value = RAW[name].strip()
    m = re.fullmatch(r"var\((--[a-z0-9-]+)\)", value)
    return resolve(m.group(1)) if m else value


def rgb(hex_: str):
    hex_ = hex_.lstrip("#")
    return [int(hex_[i:i + 2], 16) / 255 for i in (0, 2, 4)]


def lum(hex_: str) -> float:
    def ch(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in rgb(hex_))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a: str, b: str) -> float:
    la, lb = sorted((lum(resolve(a)), lum(resolve(b))), reverse=True)
    return (la + 0.05) / (lb + 0.05)


TEXT = 4.5
UI = 3.0
PAIRS = [
    # (foreground, background, minimum, where)
    ("--fg", "--bg", TEXT, "body text on the background"),
    ("--muted", "--bg", TEXT, "secondary text on the background"),
    ("--muted", "--surface", TEXT, "secondary text inside a card"),
    ("--muted", "--surface-warm", TEXT, "the “Taken” caption on a slot"),
    ("--accent", "--surface", TEXT, "link / accent text"),
    ("--accent-on", "--accent", TEXT, "the primary button label"),
    ("--accent-on", "--accent-hover", TEXT, "the button on hover"),
    ("--fg-2", "--accent-tint", TEXT, "the “Your booking” slot text"),
    ("--slot-closed-fg", "--slot-closed-bg", TEXT, "the “Booking closed” slot text"),
    ("--danger", "--danger-tint", TEXT, "the error banner text"),
    ("--warn", "--warn-tint", TEXT, "the warning banner text"),
    ("--success", "--success-tint", TEXT, "the success banner text"),
    ("--accent-hover", "--accent-tint", TEXT, "the info banner text"),
    ("--success", "--surface", TEXT, "the “Attended” mark"),
    ("--danger", "--surface", TEXT, "the “No-show” mark"),
    ("--border", "--bg", UI, "the outline of a free slot on the background"),
    ("--border", "--surface", UI, "the outline of input fields in a card"),
    ("--accent", "--accent-tint", UI, "the outline of the “Your booking” slot"),
    ("--accent", "--surface", UI, "the focus ring on a card"),
    ("--accent", "--bg", UI, "the focus ring on the background"),
    ("--danger", "--surface", UI, "the outline of a field with an error"),
]


def main() -> int:
    failed = 0
    for fg, bg, need, where in PAIRS:
        r = ratio(fg, bg)
        ok = r >= need
        failed += not ok
        print(f"{'OK  ' if ok else 'FAIL'} {r:5.2f}:1 (≥{need}) {fg} on {bg} — {where}")
    print(f"\n{len(PAIRS) - failed}/{len(PAIRS)} pairs passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

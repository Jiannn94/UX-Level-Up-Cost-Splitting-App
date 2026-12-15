#!/usr/bin/env python3
"""Calculate WCAG contrast ratios.

Usage: contrast.py '#767676/#ffffff' ['FOREGROUND/BACKGROUND' ...]

Colours are 3- or 6-digit hex. For semi-transparent colours, work out the
blended colour first.
"""
import re
import sys


def luminance(colour):
    value = colour.strip().lstrip("#")
    if not re.fullmatch(r"[0-9a-fA-F]{3}|[0-9a-fA-F]{6}", value):
        raise ValueError(f"'{colour}' is not a 3- or 6-digit hex colour")
    if len(value) == 3:
        value = "".join(c * 2 for c in value)
    channels = [int(value[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
               for c in channels]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(foreground, background):
    light, dark = sorted((luminance(foreground), luminance(background)),
                         reverse=True)
    return (light + 0.05) / (dark + 0.05)


def main(pairs):
    if not pairs or pairs[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if pairs else 2
    print("Pair | Ratio | Text 4.5:1 | Large text or non-text 3:1")
    failed = False
    for pair in pairs:
        parts = pair.split("/")
        try:
            if len(parts) != 2:
                raise ValueError(f"'{pair}' should look like '#767676/#ffffff'")
            ratio = contrast(*parts)
        except ValueError as error:
            print(f"Error: {error}", file=sys.stderr)
            failed = True
            continue
        # Cut, don't round: 4.499 must not be shown as 4.50 and read as a pass.
        shown = int(ratio * 100 + 1e-9) / 100
        verdict = ["pass" if ratio >= limit else "fail" for limit in (4.5, 3)]
        print(f"{pair} | {shown:.2f}:1 | {verdict[0]} | {verdict[1]}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

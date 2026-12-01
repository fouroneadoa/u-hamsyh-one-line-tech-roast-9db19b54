#!/usr/bin/env python3
"""One-Line Tech Roast — make.fun bounty u-hamsyh-one-line-tech-roast-9db19b54.

Entry line (92 chars, 94 bytes UTF-8, one line):
    Gmail autocomplete finished my sentence, my email, and my 2-week notice
    — I only typed 'Hi'.

Why this line (selection rationale):
  - L-TW2-06: 2 concrete anchors (Gmail autocomplete, 'Hi') + 3 beats
    (sentence -> email -> 2-week notice) + taboo punch in the final clause
    (a resignation the user never wrote).
  - L1-L5: >=2 beats; concrete number (2-week) + proper name (Gmail);
    final clause reframes the whole line (the tool did not help, it quit
    the user's job); twist = the helper betrays its own purpose.
  - Judge criteria, in order: on-topic roast of tech/AI (autocomplete);
    genuine surprise (typing 'Hi' -> a resignation); specific and
    recognisable (everyone has met autocomplete); 92 chars, every word
    earns its place; reads cleanly aloud with a clean final beat.

Duel (top 4 of 12 drafts, pairwise, both orders, judged on the judge
brief's criteria in order; 6 pairs x 2 orders = 12 calls):
  - D7 autocomplete (92ch) vs D1 CAPTCHA (108ch): D7 wins both orders.
  - D7 vs D3 password manager (106ch): D7 wins both orders.
  - D7 vs D4 2FA 30s/31s (117ch): D7 wins both orders.
  - D1 vs D3: D1 wins both orders (narrow, margin 1-2).
  - D1 vs D4: D1 wins both orders.
  - D3 vs D4: D3 wins both orders (narrow).
  Standings: D7 3-0 (6/6 calls), D1 2-1 (4/6), D3 1-2 (2/6), D4 0-3 (0/6).
  Winner: D7. WARNING: a duel win is WEAK evidence only (internal duels
  have misled submissions twice before: Thankful R2, news27 R6) — it is
  not a guarantee of a real-judge win.

Saturated angles avoided: Go if err, JS typeof null, TS any, Rust borrow
checker, Python indent/GIL, Java verbose, Kotlin !!, PHP $, COBOL/Fortran
legacy; plus field angles already submitted here: Netflix "still
watching", autocorrect, chatbot citing non-existent sources, AI apologising
then shipping the same bug, cloud = someone else's computer, AI writing
"per my last email" to its mother. No line reused from our other bounties.

Gate (verified from RULES.txt in the kit): /output/entry.txt must be
UTF-8 text of 1-160 characters, not only white space. This program also
enforces: exactly one line, no trailing newline in the file.
"""

import os
import sys

ENTRY = "Gmail autocomplete finished my sentence, my email, and my 2-week notice \u2014 I only typed 'Hi'."


def validateEntry(text):
    """Check the gate from RULES.txt: UTF-8, 1-160 chars, not only
    whitespace, exactly one line, no trailing newline."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not (1 <= len(text) <= 160):
        raise ValueError("entry must be 1-160 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing white space")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return True


def outputDir():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out:
        raise RuntimeError("neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set")
    return out


def main():
    validateEntry(ENTRY)
    out_dir = outputDir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write bytes directly: UTF-8, no trailing newline.
    with open(path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Validate and emit the Baccarat Rouge 540 home recipe entry."""
import os
import re
import sys

ENTRY_TEXT = """108 Drops, 30 ml, 21 Days: A Home Saffron-Amberwood Blend

This is an original inspired-by blend built only from the public notes of Baccarat Rouge 540. It is not the commercial formula, not a copy, and not affiliated with the brand.

Materials
You need a 30 ml glass spray bottle, a small beaker, and disposable pipettes. From hobby perfumery suppliers such as Perfumer's Apprentice or Pell Wall, buy: Ambrox Super or ambroxan 10%, hedione, ethyl maltol 10%, cedarwood Virginia oil, jasmine sambac absolute 10%, saffron accord or tincture 10%, fir balsam absolute 20%, low-atranol oakmoss absolute 10%, a labdanum-benzoin amber accord, and perfumer's alcohol.

Proportions
This makes 30 ml at about 18% parfum strength from 5.4 ml of concentrate. At roughly 20 drops per ml, measure: ambroxan 1.50 ml, 30 drops; hedione 0.90 ml, 18 drops; ethyl maltol 0.80 ml, 16 drops; cedarwood 0.60 ml, 12 drops; jasmine sambac 0.50 ml, 10 drops; saffron accord 0.40 ml, 8 drops; fir balsam 0.30 ml, 6 drops; oakmoss 0.20 ml, 4 drops; amber accord 0.20 ml, 4 drops. Total: 108 drops.

Mixing Order
Work base first: add ambroxan, amber accord, oakmoss, cedarwood, and fir balsam, then swirl. These build the amberwood and ambergris heart over a woody base. Next add hedione, then jasmine sambac. Last add saffron accord for the top. Pre-dissolve crystalline ethyl maltol in warm perfumer's alcohol before adding it; it gives the sugar cane sweetness. Swirl one minute until clear.

Dilution
Top up with perfumer's alcohol to 30 ml total, about 24.6 ml. Funnel into the spray bottle, cap tightly, and shake 30 seconds.

Maceration
Keep the sealed bottle dark at room temperature for 21 days. Shake gently daily in week one, then every few days, and rest it undisturbed for the final 48 hours. Saffron softens and the amber base rounds out.

Apply and Store
Spray 2 to 3 times on pulse points - wrists, neck, chest - over moisturised skin. Do not rub wrists together. Store upright, dark, and cool, away from sunlight. Use within 12 months.

Safety
Patch test on the inner elbow and wait 24 hours before full wear. Keep oakmoss at the low-atranol dilution shown and follow supplier IFRA guidance, as oakmoss can irritate sensitive skin. Keep away from flame and eyes, do not ingest, and keep from children and pets. Stop if irritation occurs.

Tuning
More ethyl maltol means sweeter; more cedar means drier and woodier. Change only 2 drops at a time, then macerate one more week.
"""

REQUIRED_SECTIONS = ["materials", "proportions", "mixing order", "dilution", "maceration", "apply", "store", "safety"]
REQUIRED_NOTES = ["saffron", "jasmine", "amberwood", "ambergris", "fir balsam", "cedar", "sugar cane", "ambroxan", "oakmoss"]


def fail(msg):
    print(f"FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def validate(text):
    if not text.strip():
        fail("entry is empty")
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        fail("entry is not plain ASCII")
    low = text.lower()
    for sec in REQUIRED_SECTIONS:
        if sec not in low:
            fail(f"missing required section: {sec}")
    for note in REQUIRED_NOTES:
        if note not in low:
            fail(f"missing public note: {note}")
    numbers = re.findall(r"\d+(?:\.\d+)?\s*(?:ml|drops|%|days|sprays)", low)
    if len(numbers) < 5:
        fail(f"need at least 5 numeric proportions, found {len(numbers)}")
    if "inspired-by" not in low:
        fail("missing inspired-by disclaimer")
    if "not the commercial formula" not in low:
        fail("missing not-the-commercial-formula disclaimer")
    if "not affiliated" not in low:
        fail("missing not-affiliated disclaimer")
    if "patch test" not in low:
        fail("missing patch-test safety note")
    if "ifra" not in low:
        fail("missing IFRA oakmoss caution")
    words = len(text.split())
    if not 350 <= words <= 450:
        fail(f"word count {words} outside 350-450 target")
    drops = [int(d) for d in re.findall(r"(\d+)\s*drops", low)]
    if 108 not in drops:
        fail("title/total drops figure 108 not found")


def main():
    validate(ENTRY_TEXT)
    # Cross-check entry.txt byte-for-byte if present next to this script / cwd
    candidates = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), os.path.join(os.getcwd(), "entry.txt")]
    checked = False
    for path in candidates:
        if os.path.exists(path):
            with open(path, "rb") as f:
                data = f.read()
            if data != ENTRY_TEXT.encode("ascii"):
                fail(f"entry.txt mismatch at {path}")
            checked = True
            break
    if not checked:
        fail("entry.txt not found for cross-check")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.access("/output", os.W_OK) else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(ENTRY_TEXT.encode("ascii"))
    with open(out_path, "rb") as f:
        back = f.read()
    if back != ENTRY_TEXT.encode("ascii"):
        fail("round-trip verification failed")
    words = len(ENTRY_TEXT.split())
    chars = len(ENTRY_TEXT)
    print(f"OK: wrote {out_path} ({words} words, {chars} chars)")
    print(f"Word count: {words}")
    print(f"Char count: {chars}")


if __name__ == "__main__":
    main()

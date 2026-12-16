"""Cold Email Formula Any Sales Team Can Send.

Writes one reusable, copy-paste cold email formula to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Gate: UTF-8 text of 1 to 1000 characters, not only white space.
The formula carries subject-line variants, a personalized opener
with clear placeholders, one clear call to action, and a short
follow-up, so a rep fills a few blanks and sends it for any product.
"""

import os

FORMULA = """SUBJECT (pick one):
1. {{first_name}}, quick idea for {{company}}
2. {{pain}} at {{company}}?
3. Saw {{trigger}} - worth a look?
4. How {{peer_company}} cut {{metric}} {{result}}

Hi {{first_name}} - saw {{trigger: hire/launch/post}} at {{company}}, congrats. Teams at that stage usually hit {{pain}}, and it quietly costs {{cost: hours/money per month}}.

We built {{product}} to fix exactly that: {{one_line_how}}. {{peer_company}} used it to {{proof: result + timeframe}}, with no {{objection: rip-and-replace/long setup}}.

Open to a 15-min look {{day}}? If {{pain}} is not a priority, say so and I will close the loop. - {{sender}}

P.S. Prefer proof first? I can send the 2-min teardown of how {{peer_company}} did it.

FOLLOW-UP (day 3, same thread):
{{first_name}} - floating this up. If {{pain}} is handled, tell me and I will disappear. If not, want the 2-min teardown or a 15-min call? Silence I will read as "not now" and check back next quarter. - {{sender}}"""


REQUIRED_PLACEHOLDERS = (
    "{{first_name}}", "{{company}}", "{{pain}}",
    "{{product}}", "{{proof:", "{{sender}}",
)


def check(text: str) -> None:
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"formula is {len(text)} characters, gate is 1-1000")
    if not text.strip():
        raise ValueError("formula is only white space")
    # Every load-bearing blank a rep must fill has to survive edits:
    # subject, opener, proof, and sign-off placeholders all present.
    missing = [p for p in REQUIRED_PLACEHOLDERS if p not in text]
    if missing:
        raise ValueError(f"formula lost placeholders: {missing}")


def main() -> None:
    check(FORMULA)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(FORMULA + "\n")
    # Read back and re-check what actually landed on disk, so a
    # truncated or re-encoded write fails here, not at the scorer.
    with open(path, encoding="utf-8") as fh:
        landed = fh.read()
    check(landed.rstrip("\n"))
    if landed != FORMULA + "\n":
        raise ValueError("readback does not match the formula written")


if __name__ == "__main__":
    main()

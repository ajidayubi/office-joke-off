"""One original office-life joke in a single sentence.

Writes one sentence, under 200 characters, to /output/entry.txt.
The joke is the office printer's famous law: it only ever works
when nobody needs it, and IT treats it like a pet anyway — fed on
Fridays, feared every other day of the week.
"""
import os

ENTRY_TEXT = "Our office printer only works when nobody needs it, which explains why the IT guy keeps it as a pet and feeds it paper on Fridays."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= 199, "entry must be 1-199 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

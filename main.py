"""Mom Just Learned to Text: The One-Liner - entry program.

Writes one text message of at most 120 characters, the kind a mom
sends right after learning to text, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it. The
line was picked from a 17-candidate pool across three premise
clusters (already-did-it overreach, fumble/autocorrect, wrong
recipient/read receipts); five finalists are committed as successive
revisions, champion last. This revision: 5 of 5, champion, moved
your wedding to June.
"""

import os

LINE = "I READ ALL 214 OF YOUR MESSAGES. YOU AND MAYA ARE FINE. ALSO I MOVED YOUR WEDDING TO JUNE. LOVE MOM"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

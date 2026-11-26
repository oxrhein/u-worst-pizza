#!/usr/bin/env python3
"""The Worst Pizza Topping — entry program.

The pitch is a wet-sock pizza: one damp gym sock under extra cheese,
on a crust that filed for divorce before the first bite. It lands in
one beat — you can smell the locker room, you can see the soggy sock
sagging under the cheese, and the twist comes at the very end, when
the crust itself gives up on the marriage. It names the pizza and the
topping, it is a single sales-pitch sentence, and it is not the obvious
gross-out pick: nobody orders a pizza hoping the crust files papers.

The program writes exactly that one line to entry.txt in the output
folder and nothing else: no trailing newline, no explanation. The gate
wants UTF-8 text of 1 to 200 characters that is not only whitespace,
and the checks below enforce that before anything is written.
"""

import os
from pathlib import Path

# The wet-sock pizza: a damp gym sock as the topping, extra cheese to
# hide the crime, and a crust that files for divorce before the first
# bite. Concrete, vivid, one sentence, twist at the end.
ENTRY_LINE = (
    "Try our new wet-sock pizza: one damp gym sock, extra cheese, "
    "and a crust that filed for divorce before the first bite."
)


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_line(line: str) -> None:
    """One line only: single sentence, 1-200 characters, pizza named."""
    assert line.strip(), "entry must not be only whitespace"
    assert line == line.strip(), "entry must not start or end with space"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    # It must pitch a pizza topping: both words present.
    lowered = line.lower()
    assert "pizza" in lowered, "entry must name a pizza"
    assert "sock" in lowered, "entry must name its topping"


def main() -> None:
    check_line(ENTRY_LINE)
    target = pick_output_folder() / "entry.txt"
    target.write_text(ENTRY_LINE, encoding="utf-8", newline="")
    # Read back what landed on disk and confirm it is exactly the line.
    # One read, checked twice over: as text (must equal the line) and as
    # raw bytes (must be the line's UTF-8 bytes and nothing else — no
    # trailing newline, no BOM, no padding).
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY_LINE
    assert 1 <= len(written) <= 200
    raw = target.read_bytes()
    assert raw == ENTRY_LINE.encode("utf-8"), "entry.txt must hold the line and nothing else"
    assert not raw.startswith(b"\xef\xbb\xbf"), "entry.txt must not start with a BOM"
    assert not raw.endswith(b"\n"), "entry.txt must not end with a newline"


if __name__ == "__main__":
    main()

"""Write the snooze excuse line to the output directory."""

import os

LINE = (
    "Please, I was up until 2:17 arguing with the ceiling fan, "
    "it won, it is still doing victory laps, "
    "and I need five minutes to accept defeat."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

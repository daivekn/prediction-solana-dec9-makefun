import os
from pathlib import Path

LINE = "$56.47 \u2014 SOL undercuts Dec 6's $56.49 low in a stop-hunt wick; down 18% this week and today's $58.58 low already failed."

def main():
    if not 1 <= len(LINE) <= 180:
        raise ValueError("entry line must be 1 to 180 characters")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)

if __name__ == "__main__":
    main()

import os
from pathlib import Path

LINE = (
    "I went on strike at 6:30 because after 214 mornings of screaming into "
    "your pillow, management still pays me two AA batteries, no weekends, "
    "and a Snooze slap every nine minutes, so my picket sign on the "
    "nightstand can explain your 9:04 arrival to your boss."
)

def main():
    assert 1 <= len(LINE) <= 280
    assert LINE.endswith("boss.")
    assert LINE.count(".") == 1
    assert "picket sign" in LINE and "9:04" in LINE
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()

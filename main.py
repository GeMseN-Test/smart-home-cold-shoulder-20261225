import os
from pathlib import Path

LINE = "I asked if you wanted in from the snow. You said, \u201cOnly if it's no trouble.\u201d The deadbolt reported slight resistance."

def main() -> None:
    assert 0 < len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(LINE)

if __name__ == "__main__":
    main()

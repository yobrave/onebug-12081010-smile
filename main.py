from pathlib import Path
import os

LIMIT = 280


def load(base: Path) -> str:
    raw = (base / "entry.txt").read_text(encoding="utf-8").strip()
    if not raw or raw.isspace():
        raise SystemExit("entry.txt is blank")
    if len(raw) > LIMIT:
        raise SystemExit(f"entry.txt at {len(raw)} exceeds {LIMIT}")
    return raw


def deliver(text: str) -> Path:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out.mkdir(parents=True, exist_ok=True)
    dest = out / "entry.txt"
    dest.write_text(text, encoding="utf-8")
    return dest


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    text = load(here)
    dest = deliver(text)
    print(f"ok {len(text)} chars -> {dest}")

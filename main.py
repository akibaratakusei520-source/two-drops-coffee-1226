"""One passive-aggressive note for the shared coffee machine."""
from pathlib import Path

LINE = (
    "Thank you to whoever left two drops: the rest of us also enjoy "
    "starting our morning with a warm, empty promise and a full sink."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

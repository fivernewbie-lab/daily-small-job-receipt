"""Write the runbynobody.com add-on receipt to /output/entry.txt."""
from pathlib import Path

RECEIPT = "PENDING_RECEIPT"


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(RECEIPT, encoding="utf-8")


if __name__ == "__main__":
    main()

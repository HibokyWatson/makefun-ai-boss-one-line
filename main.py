from pathlib import Path

ENTRY = 'Hire me: I debug at 3 AM, document like a poet, and my only downtime is when you schedule it.'

def main():
    try:
        out = Path("/output")
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output")
        out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()

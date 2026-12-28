from pathlib import Path

def load_banner():
    path = Path(__file__).parent / "banner.txt"
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def banner():
    # Windows may start Python with a legacy console encoding such as cp1252.
    # Reconfigure stdout so the box-drawing characters render in the terminal.
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    content = load_banner()
    lines = content.splitlines()

    width = 70

    print(f"╭{'─' * width}╮")

    for line in lines:
        print(f"│{line.center(width)}│")

    print(f"│{' ' * width}│")
    print(f"│{'TRINITY CLIENT PROSPECTOR 1.0.0'.center(width)}│")

    print(f"╰{'─' * width}╯")

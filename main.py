"""Write the morning lie one-sentence entry."""

import os

ENTRY = (
    "At 6:17 every morning I tell myself I'll get up after just five more "
    "minutes, knowing full well that snooze will steal 43 minutes and make "
    "me skip breakfast again."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

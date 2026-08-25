import sys


def compute_stats(text):
    lines = text.splitlines()
    words = text.split()
    return {
        "lines": len(lines),
        "words": len(words),
        "chars": len(text),
    }


def main():
    if len(sys.argv) != 2:
        print("Usage: python textstats.py <path>")
        sys.exit(1)

    with open(sys.argv[1], "r", encoding="utf-8") as f:
        text = f.read()

    stats = compute_stats(text)
    print(f"lines: {stats['lines']}")
    print(f"words: {stats['words']}")
    print(f"chars: {stats['chars']}")


if __name__ == "__main__":
    main()

"""The Router's Alibi — one-line make.fun entry.

Writes the router's excuse for dropping the connection at the worst
possible moment to /output/entry.txt (69 characters, no trailing newline).
"""
LINE = "I saw your search history and decided we both needed some time apart."


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

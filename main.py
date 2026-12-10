"""Print the sharpest BTC tomorrow one-line call, then save it."""
import os

ENTRY = (
    "BTC closes tomorrow at $51,240: reclaiming $50,000 after the "
    "Fed decision forces short covering, and spot ETF dip-buyers "
    "chase the breakout."
)


def main():
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()

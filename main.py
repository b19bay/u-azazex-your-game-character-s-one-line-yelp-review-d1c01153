import os

LINE = (
    "★★☆☆☆ 'Speak to the elder,' says my main quest, still unchanged. "
    "I haul 340 cheeses and 19 outfits past her door; next login, "
    "I sit on her step and won't stand until we've had that conversation."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

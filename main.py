from os import chmod, makedirs

OUT = "/output/entry.txt"
PARTS = [
    "Nadia pushed the production AWS keys to a public repo at 4:59 p.m. on a Friday, ",
    "and by 5:02 a stranger had spun up 412 miners and emailed her the bill.",
]
TEXT = "".join(PARTS)


def run():
    try:
        makedirs("/output", exist_ok=True)
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(TEXT)
        chmod(OUT, 0o644)
    except OSError:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    run()

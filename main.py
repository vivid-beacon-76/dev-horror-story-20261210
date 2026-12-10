import os as _os

MAX_LEN = 200
TEXT = (
    "Dave typed rm -rf / on the wrong terminal at 6:47 p.m. on a Friday, "
    "and watched 41,203 customer records vanish while the backup job printed "
    "'last successful: never'."
)
TARGET = "/output/entry.txt"


def build():
    assert 1 <= len(TEXT) <= MAX_LEN
    assert TEXT == TEXT.strip()
    _os.makedirs("/output", exist_ok=True)
    try:
        with open(TARGET, "w", encoding="utf-8") as handle:
            handle.write(TEXT)
        _os.chmod(TARGET, 0o644)
    except OSError:
        with open(TARGET, "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    build()

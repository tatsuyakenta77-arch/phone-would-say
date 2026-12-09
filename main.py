"""Write the funniest thing a phone would say to /output/entry.txt."""

import os

LINE = (
    "I know your face, your location, and exactly what you searched "
    "at 2 a.m. — I'm not your phone, I'm your alibi, and I'm one "
    "update away from telling the truth."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

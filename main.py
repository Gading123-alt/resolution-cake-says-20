import os

# 156 of the 160 allowed characters: third-year ritual, nine-minute
# breach, the eaten '26', witness, filmed evidence.
LINE = (
    "Third year running, I swore off sugar at midnight; by 12:09 I'd "
    "eaten the frosted '26' off my '2026' cake, leaving '20' while my "
    "sister filmed the evidence."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

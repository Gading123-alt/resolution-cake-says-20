import os

# 148 of the 160 allowed characters: resolution, breach, witness, evidence.
LINE = (
    "I swore off sugar at midnight; by 12:09 I'd eaten half the frosted "
    "'2026' off my own cake, leaving just '20' while my sister filmed it "
    "for evidence."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

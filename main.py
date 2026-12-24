import os

ENTRY = (
    "Fork-mash drained tuna with 170g Greek yogurt, mustard, lemon, chili flakes; "
    "fold in cucumber, top with chopped egg. "
    "Creamy, tangy, crunchy — 45g protein, 4 minutes, no cooking."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

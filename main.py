import os

STATUS = (
    "✅ Five-minute quick fix shipped — three days later! "
    "The typo was load-bearing, so I rebuilt the whole service "
    "around the correctly spelled version. You're welcome."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(STATUS)


if __name__ == "__main__":
    main()

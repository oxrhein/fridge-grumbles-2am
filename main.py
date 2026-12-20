import os

LINE = (
    "Since October I've guarded soup labeled DO NOT EAT, MARK; "
    "at 2 a.m. he sniffs it, nods approvingly, and renews my sentence."
)


def main():
    assert 1 <= len(LINE) <= 139
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

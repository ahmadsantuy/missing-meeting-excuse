import os

LINE = (
    "Sorry, I remembered at 9:01, panicked, and spent twenty minutes "
    "perfecting this excuse instead of just joining late."
)


def main() -> None:
    assert len(LINE.split()) <= 20
    assert len((LINE + "\n").encode("utf-8")) <= 150
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write((LINE + "\n").encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

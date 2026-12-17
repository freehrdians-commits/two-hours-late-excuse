import os

ENTRY = (
    "Boss, I dreamed the entire workday and got promoted. "
    "Then I woke up two hours late and unemployed. Coming to redo it."
)


def main():
    assert len(ENTRY.split()) <= 25, "over the 25-word limit"
    assert 1 <= len(ENTRY) <= 180, "outside the 1-180 character gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

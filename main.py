import os

TEXT = "HI SWEETIE THIS IS MOM!!! I FINALLY LEARNED TO TEXT. WHY IS EVERYONE TYPING IN SMALL LETTERS. CALL GRANDMA"


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()

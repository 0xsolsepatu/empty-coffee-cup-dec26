import os

ENTRY = (
    "3:00 pm. i'm empty, you're rereading the same email for "
    "the fourth time, and neither of us is going to fix "
    "ourselves. refill me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

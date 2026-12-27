import os

LINE = (
    "Shh — deal: nine more quiet minutes, I don't throw you at the wall, "
    "and we both pretend 6:41 was the plan Past Me actually agreed to."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

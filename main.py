import os

LINE = "4/5 stars nya~: Food bowl bottom was visible once (rude), laundry-basket bed is 10/10, staff gives decent chin rubs, room service opens doors on command!"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

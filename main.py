import os

ENTRY = (
    "★★★☆☆: a gripping mystery in which $19 left my account on the 3rd of every month "
    "for an app I opened twice, and the culprit was me, renewing it in my sleep."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

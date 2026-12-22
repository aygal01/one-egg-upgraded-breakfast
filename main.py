import os

LINE = (
    "Fry one egg in foaming miso butter until lacy-crisp and jammy-yolked, "
    "spoon the savory, caramelized butter over it, and mop it up with torn toast."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

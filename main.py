import os


def main():
    line = (
        "My phone vibrated off the nightstand into the laundry, "
        "so my alarm spent 40 minutes screaming into a hoodie."
    )
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()

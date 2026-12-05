import os

JOKE = "I asked the AI to be brief, so it wrote 'Certainly — in short:' and then used 47 bullet points to explain what 'short' means."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()

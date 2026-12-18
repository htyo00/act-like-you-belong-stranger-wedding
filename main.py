import os

ENTRY = "'Act like you belong,' Dad said; I gave a toast at a stranger's wedding and I'm still in their family group chat, voting on baby names."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

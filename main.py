import os

CALL = (
    "ETH falls to $1,407.00 on Dec 10 after the Fed hikes 25bp at "
    "2:00 p.m. ET on Dec 9. A trade above $1,467.20 proves this call wrong."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()

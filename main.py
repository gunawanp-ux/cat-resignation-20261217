"""The cat's one-line resignation letter, at most 25 words."""
import os

ENTRY = (
    "Effective immediately, I resign: the 6 a.m. wake-up service, "
    "lap-warming, and hairball artistry exceed my agreed salary of one (1) tuna, paid late."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

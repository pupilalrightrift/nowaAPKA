"""
Prosta aplikacja z harmonogramem uruchamiana przez GitHub Actions.
Zaplanowana na 5 uruchomien co 30 minut, liczac od momentu wdrozenia.
Po 5. uruchomieniu harmonogram wylacza sie automatycznie (patrz workflow).
"""

from datetime import datetime, timezone

LOG_FILE = "log.txt"
COUNTER_FILE = "run_count.txt"


def read_counter() -> int:
    try:
        with open(COUNTER_FILE, "r", encoding="utf-8") as f:
            return int(f.read().strip() or "0")
    except FileNotFoundError:
        return 0


def write_counter(value: int) -> None:
    with open(COUNTER_FILE, "w", encoding="utf-8") as f:
        f.write(str(value))


def main() -> None:
    count = read_counter() + 1
    write_counter(count)

    now_utc = datetime.now(timezone.utc)
    entry = f"[{now_utc.strftime('%Y-%m-%d %H:%M:%S')} UTC] Uruchomienie nr {count} z 5.\n"

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(entry)

    print(entry.strip())


if __name__ == "__main__":
    main()

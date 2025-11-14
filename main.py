#!/usr/bin/env python3
import sys
from typing import List, Dict, Callable


def parse_log_line(line: str) -> Dict[str, str]:
    """
    Парсить один рядок логу у словник з ключами:
    date, time, level, message.

    Очікуваний формат:
    YYYY-MM-DD HH:MM:SS LEVEL Message text...
    """
    parts = line.strip().split(maxsplit=3)

    # Якщо формат зламаний — повертаємо порожній словник
    if len(parts) < 4:
        return {}

    date, time, level, message = parts
    return {
        "date": date,
        "time": time,
        "level": level.upper(),
        "message": message,
    }


def load_logs(file_path: str) -> List[Dict[str, str]]:
    """
    Зчитує лог-файл та повертає список словників
    (по одному на кожен коректний рядок).
    """
    logs: List[Dict[str, str]] = []

    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue  # пропускаємо порожні рядки
            parsed = parse_log_line(line)
            if parsed:
                logs.append(parsed)
            # якщо parsed порожній — просто ігноруємо кривий рядок

    return logs


def filter_logs_by_level(logs: List[Dict[str, str]], level: str) -> List[Dict[str, str]]:
    """
    Фільтрує логи за рівнем логування (INFO, ERROR, DEBUG, WARNING).

    Використовує функціональний підхід через filter() + лямбда.
    """
    level = level.upper()
    return list(filter(lambda log: log.get("level") == level, logs))


def count_logs_by_level(logs: List[Dict[str, str]]) -> Dict[str, int]:
    """
    Підраховує, скільки записів є для кожного рівня логування.

    Повертає словник формату:
    {
        "INFO": 4,
        "ERROR": 2,
        ...
    }
    """
    counts: Dict[str, int] = {}

    for log in logs:
        level = log.get("level", "UNKNOWN")
        counts[level] = counts.get(level, 0) + 1

    # Можемо гарантувати наявність ключів навіть якщо їх немає в логах
    for level in ("INFO", "DEBUG", "ERROR", "WARNING"):
        counts.setdefault(level, 0)

    return counts


def display_log_counts(counts: Dict[str, int]) -> None:
    """
    Форматовано виводить таблицю з кількістю записів
    для кожного рівня логування.
    """
    # Трохи «красоти» – автоматичні ширини колонок
    level_header = "Рівень логування"
    count_header = "Кількість"

    max_level_len = max(len(level_header), *(len(lvl) for lvl in counts.keys()))
    max_count_len = max(len(count_header), *(len(str(v)) for v in counts.values()))

    header = f"{level_header:<{max_level_len}} | {count_header:>{max_count_len}}"
    separator = "-" * max_level_len + "-|-" + "-" * max_count_len

    print(header)
    print(separator)

    # Виводимо тільки відомі рівні в зрозумілому порядку
    for level in ("INFO", "DEBUG", "ERROR", "WARNING"):
        value = counts.get(level, 0)
        print(f"{level:<{max_level_len}} | {value:>{max_count_len}}")


def main() -> None:
    """
    Точка входу скрипта.

    Використання:
        python main.py path/to/logfile.log
        python main.py path/to/logfile.log error
    """
    if len(sys.argv) < 2:
        print("Використання: python main.py path/to/logfile.log [level]")
        sys.exit(1)

    file_path = sys.argv[1]
    level_arg = sys.argv[2] if len(sys.argv) >= 3 else None

    try:
        logs = load_logs(file_path)
    except FileNotFoundError:
        print(f"Помилка: файл '{file_path}' не знайдено.")
        sys.exit(1)
    except OSError as e:
        print(f"Помилка при читанні файлу '{file_path}': {e}")
        sys.exit(1)

    if not logs:
        print("Файл логів порожній або не містить коректних рядків.")
        sys.exit(0)

    # Підрахунок і вивід статистики по рівнях
    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    # Якщо користувач попросив певний рівень — показуємо деталі
    if level_arg:
        level = level_arg.upper()
        filtered = filter_logs_by_level(logs, level)

        print()  # порожній рядок для читабельності
        print(f"Деталі логів для рівня '{level}':")

        if not filtered:
            print(f"(Записів рівня '{level}' не знайдено.)")
            return

        for log in filtered:
            # Формат: 2024-01-22 09:00:45 - Message...
            print(f"{log['date']} {log['time']} - {log['message']}")


if __name__ == "__main__":
    main()

import sys
from collections import Counter

# завантаження логів з файлу, відкриває файл,
# читає кожен рядок і застосовує до нього функцію parse_log_line,
# зберігаючи результати в список.

def load_logs(file_path: str) -> list:
    logs = []
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                logs.append(parse_log_line(line))
    except FileNotFoundError:
        return ["File not found."]
    return logs

#приймає рядок з логу як вхідний параметр і повертає словник з розібраними компонентами: дата, час, рівень, повідомлення.
# Використовуйте методи рядків, такі як split(), для розділення рядка на частини
def parse_log_line(line: str) -> dict:
    words = line.split(maxsplit=3)
    date, time, level, message = words
    parsed_logs = {"date": date, "time": time, "level": level, "message": message}
    return parsed_logs

# фільтрація логів за рівнем
def filter_logs_by_level(logs: list, level: str=None) -> list:
    logs_details = []
    if level is not None:
        for log in logs:
            if log["level"] == level:
                logs_details.append(f"{log['date']} {log['time']} - {log['message']}")

    return logs_details


# підрахунок записів за рівнем логування
def count_logs_by_level(logs: list) -> dict:
    counts = Counter(log["level"] for log in logs)
    return dict(counts)

# форматує та виводить результати, вона приймає результати виконання функції count_logs_by_level
def display_log_counts(counts: dict):
    print(f"{'Рівень логування':<17} | {'Кількість':<10}")
    print("-" * 17 + "-|-" + "-" * 10)
    for level, count in counts.items():
        print(f"{level:<17} | {count:<8}")
    print(" ")

# path = "C:/Users/iskor/OneDrive/Educations/goit-algo-hw-05/log.txt"
def main():
    args = sys.argv[1:]
    if len(args) == 1:
        path = args[0]
        logs = load_logs(path)
        if logs:
            display_log_counts(count_logs_by_level(logs))
        else:
            print("Логи не завантажені.")
    elif len(args) == 2:
        path = args[0]
        level = args[1]
        level = level.upper()
        logs = load_logs(path)
        if logs:
            display_log_counts(count_logs_by_level(logs))
            filtered = filter_logs_by_level(logs, level)
            if filtered:
                print(f"\nДеталі логів для рівня {level.upper()}:")
                for line in filtered:
                    print(line)
            else:
                print(f"Дані для {level.upper()} не знайдено, перевірте введення параметру.")
    else:
        return "Please provide path an level optionally"

if __name__ == "__main__":
    main()
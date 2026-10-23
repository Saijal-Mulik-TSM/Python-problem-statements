
import csv
import json
from pathlib import Path


def parse_csv(file_path):
    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def parse_json(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def parse_file(file_path):
    path = Path(file_path)

    if not path.exists():
        print("Error: File not found.")
        return

    try:
        if path.suffix.lower() == ".csv":
            data = parse_csv(path)
        elif path.suffix.lower() == ".json":
            data = parse_json(path)
        else:
            print("Unsupported file type. Use CSV or JSON.")
            return

        print("\nParsed data:")
        print(json.dumps(data, indent=4, ensure_ascii=False))

    except (OSError, csv.Error, json.JSONDecodeError) as error:
        print(f"Error parsing file: {error}")


def main():
    file_path = input("Enter the CSV or JSON file path: ").strip()
    parse_file(file_path)


if __name__ == "__main__":
    main()

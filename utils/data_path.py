# data_path

import json
from pathlib import Path

_DATA_PATH = (Path(__file__).parent / ".." / "data").resolve()


if not _DATA_PATH.is_dir():
    _DATA_PATH.mkdir(parents=True)


def write_json_file(obj, filename):
    with open(_DATA_PATH / filename, mode="w", encoding="utf-8") as file:
        json.dump(obj, file, ensure_ascii=False, indent=2)


def read_json_file(filename):
    try:
        data = None

        with open(_DATA_PATH / filename, mode="r", encoding="utf-8") as file:
            data = json.load(file)

        return data

    except FileNotFoundError:
        return None


if __name__ == "__main__":
    print(_DATA_PATH)

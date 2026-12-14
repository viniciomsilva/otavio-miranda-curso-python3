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
    fp_data = None

    with open(_DATA_PATH / filename, mode="r", encoding="utf-8") as file:
        fp_data = json.load(file)

    return fp_data


if __name__ == "__main__":
    print(_DATA_PATH)

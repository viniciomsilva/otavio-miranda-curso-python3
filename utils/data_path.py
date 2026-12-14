# data_path

from pathlib import Path

_DATA_PATH = (Path(__file__).parent / ".." / "data").resolve()


if not _DATA_PATH.is_dir():
    _DATA_PATH.mkdir(parents=True)


if __name__ == "__main__":
    print(_DATA_PATH)

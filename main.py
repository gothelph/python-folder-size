"""Посчитать обычные файлы в папке и их общий размер."""

import argparse
import os
import stat
from pathlib import Path


def fail_on_walk_error(error: OSError) -> None:
    raise error


def folder_size(root: Path) -> tuple[int, int]:
    count = total = 0
    for folder, _, filenames in os.walk(root, followlinks=False, onerror=fail_on_walk_error):
        for name in filenames:
            info = (Path(folder) / name).lstat()
            if stat.S_ISREG(info.st_mode):
                count += 1
                total += info.st_size
    return count, total


def main() -> None:
    parser = argparse.ArgumentParser(description="Размер файлов в папке и её подпапках")
    parser.add_argument("folder", type=Path, metavar="ПАПКА")
    args = parser.parse_args()
    if not args.folder.is_dir():
        parser.error("Укажите существующую папку.")
    try:
        count, total = folder_size(args.folder)
    except OSError as exc:
        parser.exit(1, f"Не удалось прочитать папку: {exc}\n")
    print(f"Файлов: {count}")
    print(f"Размер: {total} байт")


if __name__ == "__main__":
    main()

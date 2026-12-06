"""Sudoku solver.

Чтение задания из файла (Tasks/*.txt), решение и вывод в консоль.

Формат файла: 9 строк по 9 значений, разделённых пробелом.
Неизвестные значения обозначены "-" или "0".
"""

import sys
import time
from pathlib import Path


def load_board(path):
    """Читает поле 9x9 из файла. Пустые клетки -> 0."""
    board = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        row = []
        for token in line.split():
            ch = token.replace("-", "0")
            value = int(ch) if ch.isdigit() else 0
            if not 0 <= value <= 9:
                raise ValueError(f"Некорректное значение {token!r} в {path}")
            row.append(value)
        if len(row) != 9:
            raise ValueError(f"В строке {len(row)} значений вместо 9: {line!r}")
        board.append(row)
    if len(board) != 9:
        raise ValueError(f"В файле {len(board)} строк вместо 9: {path}")
    return board


def is_valid(board, r, c, v):
    """Можно ли поставить v в клетку (r, c)."""
    for i in range(9):
        if board[r][i] == v or board[i][c] == v:
            return False
    br, bc = 3 * (r // 3), 3 * (c // 3)
    for i in range(br, br + 3):
        for j in range(bc, bc + 3):
            if board[i][j] == v:
                return False
    return True


def solve(board):
    """Решение методом перебора с возвратом. True, если решение найдено."""
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                for v in range(1, 10):
                    if is_valid(board, r, c, v):
                        board[r][c] = v
                        if solve(board):
                            return True
                        board[r][c] = 0
                return False
    return True


def print_board(board, title=None):
    """Вывод поля в консоль."""
    if title:
        print(title)
    for r in range(9):
        if r % 3 == 0 and r:
            print("------+-------+------")
        cells = []
        for c in range(9):
            v = board[r][c]
            cells.append(str(v) if v else ".")
            if c % 3 == 2 and c != 8:
                cells.append("|")
        print(" ".join(cells[:3]) + "| " + " ".join(cells[4:7]) + "| " + " ".join(cells[8:]))
    print()


def main():
    tasks_dir = Path(__file__).parent / "Tasks"
    files = sorted(tasks_dir.glob("*.txt")) if tasks_dir.is_dir() else []

    # Файлы можно передать и аргументами командной строки
    args = sys.argv[1:]
    files = [Path(a) for a in args] if args else files

    if not files:
        print(f"Задания не найдены (папка {tasks_dir})")
        return

    for path in files:
        board = load_board(path)
        print("=" * 23)
        print_board(board, f"Задание: {path.name}")
        solved = [row[:] for row in board]
        start = time.perf_counter()
        ok = solve(solved)
        elapsed = time.perf_counter() - start
        if ok:
            print_board(solved, f"Решение: {path.name}")
            print(f"Время решения: {elapsed * 1000:.3f} мс\n")
        else:
            print(f"Решение не найдено: {path.name}")
            print(f"Время поиска: {elapsed * 1000:.3f} мс\n")


if __name__ == "__main__":
    main()

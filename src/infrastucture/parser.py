from domain.cell_type import CellType
from domain.maze import Maze

REVERSE_GRAPHICS: dict[str, CellType] = {
    " ": CellType.EMPTY,
    "#": CellType.WALL,
    ".": CellType.IN_PATH,
    "O": CellType.START,
    "X": CellType.END,
    "~": CellType.SWAMP,
    ":": CellType.SAND,
    "o": CellType.COIN,
    "+": CellType.ACCELERATION,
    "░": CellType.WALL,
    "◦": CellType.IN_PATH,
    "ᘒ": CellType.START,
    "྾": CellType.END,
    "≋": CellType.SWAMP,
    "∻": CellType.SAND,
    "ᚖ": CellType.COIN,
    "»": CellType.ACCELERATION,
}


class Parser:
    """Класс для парсинга лабиринта."""

    @staticmethod
    def get_maze_from_lines(lines: list[str]) -> Maze:
        """Возвращает обьект класса Maze полученный из строки."""
        matrix: list[list[CellType]] = [
            [REVERSE_GRAPHICS[char] for char in row] for row in lines
        ]

        return Maze(len(matrix), len(matrix[0]), matrix)

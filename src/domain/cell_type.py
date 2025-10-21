from enum import StrEnum


class CellType(StrEnum):
    """Класс для перечесления типов ячеек лабирианта."""

    EMPTY = " "
    WALL = "#"
    IN_PATH = "."
    START = "O"
    END = "X"

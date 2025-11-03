from enum import StrEnum, auto


class CellType(StrEnum):
    """Класс для перечесления типов ячеек лабирианта."""

    EMPTY = auto()
    WALL = auto()
    IN_PATH = auto()
    START = auto()
    END = auto()
    SWAMP = auto()
    SAND = auto()
    COIN = auto()
    ACCELERATION = auto()

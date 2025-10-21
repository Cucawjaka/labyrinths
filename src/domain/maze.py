import random

from domain.cell_type import CellType
from domain.path import Path
from domain.point import Point


class Maze:
    """Класс, представляющий лабиринт."""

    def __init__(
        self, height: int, width: int, maze: list[list[CellType]] | None = None
    ) -> None:
        self._maze: list[list[CellType]] = maze or [
            [CellType.WALL] * width for _ in range(height)
        ]

        self._height: int = height
        self._width: int = width

    def validate_point(self, point: Point) -> bool:
        """Функция проверяет существование точки в матрице лабиринта."""
        return 0 <= point.x < self._height and 0 <= point.y < self._width

    def set_cell(self, cell: CellType, point: Point) -> None:
        """Функция устанавливает тип ячейки в лабиринте."""
        self._maze[point.x][point.y] = cell

    def get_neighbors(self, point: Point, step: int = 1) -> list[Point]:
        """Функция возвращает список соседей конкретной ячейки на расстоянии step."""
        neighbors: list[Point] = []

        for dx, dy in [(-step, 0), (step, 0), (0, -step), (0, step)]:
            new_x, new_y = point.x + dx, point.y + dy
            if 0 <= new_x < self._height and 0 <= new_y < self._width:
                neighbors.append(Point(new_x, new_y))

        return neighbors

    def set_walls(self) -> None:
        """Функция устанавливает дополнительный уровень стен вокруг лабиринта."""
        self._maze.insert(0, [CellType.WALL] * self._width)
        self._maze.append([CellType.WALL] * self._width)

        for row in self._maze:
            row.insert(0, CellType.WALL)
            row.append(CellType.WALL)

    def __str__(self) -> str:
        result: str = ""
        for row in self._maze:
            result += "".join(cell.value for cell in row) + "\n"

        return result

    def is_cell_wall(self, point: Point) -> bool:
        """Функция проверяет, является ли ячейка стеной."""
        return self._maze[point.x][point.y] == CellType.WALL

    def get_random_point(self) -> Point:
        """Функция возвращает случайную точку, принадлежащую лабиринту."""
        return Point(
            x=random.randint(0, self._height - 1),
            y=random.randint(0, self._width - 1),
        )

    def accept_path(self, path: Path) -> None:
        """Функция рисует путь в лабиринте."""
        for point in path.path:
            self._maze[point.x][point.y] = CellType.IN_PATH
        self._maze[path.start.x][path.start.y] = CellType.START
        self._maze[path.end.x][path.end.y] = CellType.END

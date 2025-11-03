from domain.cell_type import CellType
from domain.maze import Maze


class Renderer:
    """Класс для визуализации лабиринта."""

    def __init__(self, graphics: dict[CellType, str]) -> None:
        self._graphics: dict[CellType, str] = graphics

    def render(self, maze: Maze) -> str:
        """Превращает лабиринт в строку для вывода в файл или на консоль."""
        result: str = ""
        for row in maze.matrix:
            result += "".join(self._graphics[cell] for cell in row) + "\n"

        return result

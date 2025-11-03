import random

from domain.cell_type import CellType
from domain.interfaces.generator import IGenerator
from domain.maze import Maze
from domain.point import Point


class PrimGenerator(IGenerator):
    """Класс-генератор лабиринта алгоритмом Прима."""

    def generate(self) -> Maze:
        """Функция для генерации."""
        start_point: Point = self._maze.get_random_point()
        self._maze.set_cell(CellType.EMPTY, start_point)

        visited: set[Point] = {start_point}
        neighbors = [
            (neighbor, start_point)
            for neighbor in self._maze.get_neighbors(start_point, 2)
        ]

        while neighbors:
            next_cell, parent = random.choice(neighbors)
            neighbors.remove((next_cell, parent))

            wall: Point = Point.between(parent, next_cell)

            if next_cell in visited:
                continue

            self._maze.set_cell(CellType.EMPTY, wall)
            self._maze.set_cell(CellType.EMPTY, next_cell)

            visited.add(next_cell)
            neighbors.extend(
                (neighbor, next_cell)
                for neighbor in self._maze.get_neighbors(next_cell, 2)
                if neighbor not in visited
            )

        self._set_surfaces(start_point)
        self._maze.set_walls()

        return self._maze

import random
from abc import ABC, abstractmethod
from collections import deque

from domain.cell_type import CellType
from domain.maze import Maze
from domain.point import Point

SURFACE_SKIP_CHANCE = 0.3
MAX_SURFACES_AREA_PERCENT = 0.1


class IGenerator(ABC):
    """Класс-генератор лабиринта."""

    def __init__(self, height: int, width: int) -> None:
        self._maze: Maze = Maze(height, width)
        self._start: Point

    @abstractmethod
    def generate(self) -> Maze:
        """Функция для генерации."""
        ...

    def _set_surfaces(self, start_point: Point) -> None:
        potential_surfaces: set[Point] = self._maze.get_set_of_potential_surfaces(
            start_point
        )
        surfaces: list[CellType] = [
            cell
            for cell in CellType
            if cell not in [CellType.START, CellType.END, CellType.EMPTY, CellType.WALL]
        ]
        max_surfaces_area: int = int(MAX_SURFACES_AREA_PERCENT * self._maze.get_area())
        current_surfaces_area: int = 0

        while (
            surfaces
            and potential_surfaces
            and current_surfaces_area < max_surfaces_area
        ):
            if random.random() < SURFACE_SKIP_CHANCE:
                surfaces.pop(random.randrange(len(surfaces)))
                continue
            point: Point = random.choice(tuple(potential_surfaces))

            new_surface: CellType = random.choice(surfaces)
            surfaces.remove(new_surface)
            surface_radius: int = random.randint(1, int(max_surfaces_area ** (1 / 2)))

            queue: deque[tuple[Point, int]] = deque([(point, 0)])
            while queue:
                current, dist = queue.popleft()
                if dist > surface_radius:
                    continue
                self._maze.set_cell(new_surface, current)
                potential_surfaces.discard(current)
                current_surfaces_area += 1

                for neighbor in self._maze.get_neighbors(current):
                    if neighbor in potential_surfaces:
                        queue.append((neighbor, dist + 1))

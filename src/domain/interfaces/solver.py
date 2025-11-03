import itertools
from abc import ABC, abstractmethod

from domain.maze import Maze
from domain.path import Path
from domain.point import Point
from exceptions.domain_errors import PointError, SolverError

INF = 10**10


class ISolver(ABC):
    """Класс для решения лабиринта определенным алгоритмом."""

    def __init__(self, maze: Maze) -> None:
        self._maze: Maze = maze
        self._start: Point | None = None
        self._end: Point | None = None

        self._counter = itertools.count()

    @abstractmethod
    def solve(self) -> Path:
        """Функция для решения лабиринта."""
        ...

    def set_start(self, point: Point) -> None:
        """Функция для задания стартовой точки в лабиринте."""
        if self._maze.validate_point(point) and not self._maze.is_cell_wall(point):
            self._start = point
        else:
            raise PointError

    def set_end(self, point: Point) -> None:
        """Функция для задания конечной точки в лабиринте."""
        if self._maze.validate_point(point) and not self._maze.is_cell_wall(point):
            self._end = point
        else:
            raise PointError

    def _make_path(self, parents: dict[Point, Point]) -> Path:
        if not self._start or not self._end:
            raise SolverError

        path: list[Point] = []
        current_point: Point | None = self._end
        while current_point != self._start:
            if not current_point:
                msg: str = "It is impossible to build a path in a labyrinth"
                raise SolverError(msg)

            path.append(current_point)
            current_point = parents.get(current_point)

        path.append(self._start)
        path.reverse()

        return Path(path, self._start, self._end)

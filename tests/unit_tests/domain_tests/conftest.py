import pytest

from domain.maze import Maze
from domain.point import Point


@pytest.fixture
def point() -> Point:
    """Фикстура возвращает экземпляр класса точки."""
    return Point(1, 1)


@pytest.fixture
def maze() -> Maze:
    """Фикстура возвращает лабиринт размером 2x2."""
    return Maze(2, 2)

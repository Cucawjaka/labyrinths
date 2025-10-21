import pytest

from domain.maze import Maze
from domain.point import Point


@pytest.fixture
def point() -> Point:
    return Point(1, 1)


@pytest.fixture
def maze() -> Maze:
    return Maze(2,2)


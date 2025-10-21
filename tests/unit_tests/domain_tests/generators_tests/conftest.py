import pytest
from pytest_mock import MockerFixture
from domain.generators.dfs import DFSGenerator
from domain.generators.prim import PrimGenerator
from domain.maze import Maze
from domain.point import Point

@pytest.fixture
def mock_maze(mocker) -> Maze:
    maze = mocker.Mock(spec=Maze)

    maze.get_random_point.return_value = Point(0, 0)

    maze.get_neighbors.return_value = [Point(2,0), Point(0,2)]
    maze.set_cell.return_value = None
    maze.set_walls.return_value = None

    return maze



@pytest.fixture
def dfs(mocker: MockerFixture, mock_maze: Maze) -> DFSGenerator:
    mocker.patch('domain.interfaces.generator.Maze', return_value=mock_maze)
    return DFSGenerator(5,5)


@pytest.fixture
def prim(mocker: MockerFixture, mock_maze: Maze) -> PrimGenerator:
    mocker.patch('domain.interfaces.generator.Maze', return_value=mock_maze)
    return PrimGenerator(5,5)


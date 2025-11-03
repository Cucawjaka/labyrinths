import pytest

from exceptions.infrastructure_errors import FileDoesntExistError
from infrastucture.repositories.maze_repository import MazeRepository


def test_load_with_error() -> None:
    """Проверка выбрасывания исключения при загрузке из несуществующего файла."""
    repo: MazeRepository = MazeRepository()

    with pytest.raises(FileDoesntExistError):
        repo.load("doesnt_exist.txt")

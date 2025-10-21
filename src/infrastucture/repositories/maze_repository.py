from pathlib import Path

from domain.cell_type import CellType
from domain.maze import Maze
from exceptions.infrastructure_errors import FileDoesntExistError, RepositoryError


class MazeRepository:
    """Класс для сохранения и загрузки лабиринта."""

    def save(self, str_path: str | None, maze: Maze) -> None:
        """Функция для сохранения лабиринта в файл (или на консоль)."""
        if str_path:
            path: Path = Path(str_path)

            path.parent.mkdir(parents=True, exist_ok=True)

            with path.open("w", encoding="utf-8") as f:
                f.write(str(maze))
        else:
            print(maze)

    def load(self, str_path: str) -> Maze:
        """Функция для загрузки лабиринта из файла."""
        path: Path = Path(str_path)

        if not path.exists():
            msg = f"Файл {str_path} не найден"
            raise FileDoesntExistError(msg)

        with path.open("r", encoding="utf-8") as f:
            lines: list[str] = [line.strip() for line in f]

            matrix: list[list[CellType]] = [
                [CellType(char) for char in row] for row in lines
            ]

            if not matrix or not matrix[0]:
                raise RepositoryError

        return Maze(len(matrix), len(matrix[0]), matrix)

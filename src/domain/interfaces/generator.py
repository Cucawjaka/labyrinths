from abc import ABC, abstractmethod

from domain.maze import Maze


class IGenerator(ABC):
    """Класс-генератор лабиринта."""

    def __init__(self, height: int, width: int) -> None:
        self._maze: Maze = Maze(height, width)

    @abstractmethod
    def generate(self) -> Maze:
        """Функция для генерации."""
        ...

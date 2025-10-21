from typing import Protocol


class ICommand(Protocol):
    """Интерфейс класса-команды."""

    def execute(self) -> None:
        """Функция выполнения команды."""
        ...

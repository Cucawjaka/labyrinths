from dataclasses import dataclass

from domain.point import Point


@dataclass(frozen=True)
class Path:
    """Класс, представляющий путь в лабиринте."""

    path: list[Point]
    start: Point
    end: Point

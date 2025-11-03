from dataclasses import dataclass

from exceptions.domain_errors import InvalidPointFormatError

COORDINATES_COUNT = 2


@dataclass(frozen=True)
class Point:
    """Точка в лабиринте."""

    x: int
    y: int

    def get_geometry_distance(self, other: "Point") -> int:
        """Функция считает Манхэттенское расстояние между точками."""
        return abs(self.x - other.x) + abs(self.y - other.y)

    @classmethod
    def between(cls, a: "Point", b: "Point") -> "Point":
        """Функция возвращает точку,находящуюся посередине между точками-аргументами."""
        return cls(
            (a.x + b.x) // 2,
            (a.y + b.y) // 2,
        )

    @classmethod
    def from_str(cls, str_point: str) -> "Point":
        """Функция для создания класса точки, по строковым координатам."""
        args: list[str] = str_point.split(",")
        if len(args) != COORDINATES_COUNT:
            msg = f"Invalid point format: {str_point}, expected format: x,y"
            raise InvalidPointFormatError(msg)

        try:
            x = int(args[0])
            y = int(args[1])
        except ValueError:
            msg = f"Invalid point coordinates: {str_point}, expected integers"
            raise InvalidPointFormatError(msg) from None

        return cls(x, y)

    def __hash__(self) -> int:
        return hash((self.x, self.y))

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, Point):
            return False
        return self.x == value.x and self.y == value.y

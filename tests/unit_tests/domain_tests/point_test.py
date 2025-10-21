import pytest
from domain.point import Point
from exceptions.domain_errors import InvalidPointFormatError


def test_get_geometry_distance(point: Point) -> None:
    other: Point = Point(2, 2)

    assert point.get_geometry_distance(other) == 2


def test_between(point: Point) -> None:
    other = Point(3,3)

    between_point: Point = Point.between(point, other)

    assert between_point.x == 2
    assert between_point.y == 2


def test_from_str() -> None:
    point_from_str: Point = Point.from_str("2,2")

    assert point_from_str.x == 2
    assert point_from_str.y == 2


def test_from_str_with_invalid_format() -> None:
    with pytest.raises(InvalidPointFormatError):
        Point.from_str("11")


def test_from_str_with_invalid_coordinates() -> None:
    with pytest.raises(InvalidPointFormatError):
        Point.from_str("11,a")

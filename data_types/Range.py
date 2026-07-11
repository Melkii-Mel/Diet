from dataclasses import dataclass
from typing import Self


@dataclass
class Range:
    min: float | None
    max: float | None

    def __mul__(self, other: float | Self | (float, float)) -> Self:
        if isinstance(other, Range):
            return Range(
                self.min * other.min,
                self.max * other.max,
            )
        if _is_tuple_point(other):
            return Range(
                self.min * other[0],
                self.max * other[1],
            )
        return Range(
            self.min * other,
            self.max * other,
        )

    def __rmul__(self, scalar: float | Self) -> Self:
        return self * scalar

    def __truediv__(self, other: float | Self) -> Self:
        return self * (1 / other)


def _is_tuple_point(value):
    return isinstance(value, tuple) and len(value) == 2

"""Cross-colour loads for finite nonnegative integer inventories."""

from collections.abc import Hashable, Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class CrossSums:
    """An immutable lookup table. Bit t means a pair with total t exists."""

    mask: int
    _rows: tuple[tuple[Hashable, int], ...]

    def witness(self, total: int):
        """Return two (colour, value) pairs with different colours or None."""
        _check(total)
        if not self.mask >> total & 1:
            return None
        for i, (c, row) in enumerate(self._rows):
            for x in _bits(row):
                if x > total:
                    break
                for d, other in self._rows[i + 1:]:
                    if other >> (total - x) & 1:
                        return ((c, x), (d, total - x))
        raise RuntimeError("inconsistent table")

    def totals(self):
        """Yield attainable totals in ascending order."""
        yield from _bits(self.mask)


def _check(x):
    if type(x) is not int or x < 0:
        raise ValueError("expected nonnegative integer")


def _bits(row):
    while row:
        bit = row & -row
        yield bit.bit_length() - 1
        row ^= bit


def build(items: Iterable[tuple[Hashable, int]]) -> CrossSums:
    """Aggregate loads, using one integer shift per distinct (colour, load)."""
    groups = {}
    for c, x in items:
        _check(x)
        groups[c] = groups.get(c, 0) | (1 << x)
    prior = mask = 0
    for row in groups.values():
        for x in _bits(row):
            mask |= prior << x
        prior |= row
    return CrossSums(mask, tuple(groups.items()))

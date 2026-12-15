# Color sums

Which payload totals are possible if you must buy exactly two packages,
one from each of two different vendors? Use a bitset to index all totals
and recover individual choices on demand. Python 3.10+, standard library
only.

```pycon
>>> from color_sums import build
>>> table = build([("A", 2), ("A", 5), ("B", 2), ("B", 7)])
>>> list(table.totals())
[4, 7, 9, 12]
>>> table.witness(4)
(('A', 2), ('B', 2))
>>> table.witness(10) is None
True

```

Supply hashable vendor labels and nonnegative integer payloads. Equal
payloads are allowed; equal vendors are not. Repeated identical entries
do not change the result. The order of first occurrence determines the
vendor search order. Use `build` rather than constructing a table by hand.

The prefix bitset stores the union of all loads supplied by **earlier**
vendors. For each load of the current vendor shift that mask by the
load and OR it into the result. Only then add the vendor to the prefix.
This covers both directions of every admissible unordered pair exactly
once as a vendor pairing; many pairs can produce the same total. Witness
recovery is a separate linear scan of earlier-vendor loads with membership
queries against the other vendor rows.

Dense integer masks scale with the largest payload, not the number of
items. Use this for bounded ranges and trusted input sizes, not enormous
sparse coordinates. There is one shift per distinct vendor-load pair
after grouping, and a mask per vendor. Python big integer operations
take time proportional to their word length.

Run `python -B -m unittest` and `python -B -m doctest README.md`.
Tests compare totals and witnesses with direct pairing on all 4,096
subsets of a 12-item universe and 400 seeded random inventories.

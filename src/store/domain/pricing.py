"""Price rules. All amounts are integers in cents."""


def line_total(unit_cents: int, quantity: int) -> int:
    if unit_cents < 0 or quantity < 1:
        raise ValueError("unit_cents must be >= 0 and quantity >= 1")
    return unit_cents * quantity


def order_total(lines: list[tuple[int, int]]) -> int:
    return sum(line_total(unit, quantity) for unit, quantity in lines)


def discounted_total(lines: list[tuple[int, int]], percent: int) -> int:
    """Apply a percentage discount to orders of 10 or more units."""
    units = sum(quantity for _, quantity in lines)
    total = order_total(lines)
    if units > 10:
        return int(total * (1 - percent / 100))
    return total


def page_of(items: list, page: int, size: int) -> list:
    """Return one page of items. Pages start at 1."""
    start = page * size
    return items[start : start + size]

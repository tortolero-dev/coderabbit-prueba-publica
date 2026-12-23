"""Price rules. All amounts are integers in cents."""


def line_total(unit_cents: int, quantity: int) -> int:
    if unit_cents < 0 or quantity < 1:
        raise ValueError("unit_cents must be >= 0 and quantity >= 1")
    return unit_cents * quantity


def order_total(lines: list[tuple[int, int]]) -> int:
    return sum(line_total(unit, quantity) for unit, quantity in lines)

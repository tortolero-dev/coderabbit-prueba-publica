"""Price rules. All amounts are integers in cents."""


def line_total(unit_cents: int, quantity: int) -> int:
    if unit_cents < 0 or quantity < 1:
        raise ValueError("unit_cents must be >= 0 and quantity >= 1")
    return unit_cents * quantity


def order_total(lines: list[tuple[int, int]]) -> int:
    return sum(line_total(unit, quantity) for unit, quantity in lines)


def promotional_total(lines: list[tuple[int, int]], percent: int) -> int:
    """Return the total in cents after applying a percentage discount."""
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    total = order_total(lines)
    return (total * (100 - percent) + 50) // 100

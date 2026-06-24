def is_sorted_ascending(values: list[float]) -> bool:
    return all(values[i] <= values[i + 1] for i in range(len(values) - 1))


def is_sorted_descending(values: list[float]) -> bool:
    return all(values[i] >= values[i + 1] for i in range(len(values) - 1))


def is_sorted_alphabetically(values: list[str], direction: str) -> bool:
    sorted_values = sorted(values, reverse=(direction == "desc"))
    return values == sorted_values

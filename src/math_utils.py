# math utils
from typing import Iterable, List, Optional


def safe_divide(a: float, b: float, default: Optional[float] = None) -> Optional[float]:
    """
    Safely divide a by b.

    If b == 0:
        - return `default` if provided
        - otherwise raise ZeroDivisionError
    """
    if b == 0:
        if default is not None:
            return default
        raise ZeroDivisionError("Division by zero")

    return a / b


def mean(values: Iterable[float], default: Optional[float] = None) -> Optional[float]:
    """
    Compute the arithmetic mean of an iterable of numbers.

    - If there are no values and `default` is provided, return `default`.
    - If there are no values and `default` is None, raise ValueError.
    """
    vals = list(values)
    if not vals:
        if default is not None:
            return default
        raise ValueError("Cannot compute mean of empty iterable")

    return sum(vals) / len(vals)


def moving_average(values: List[float], window_size: int) -> List[float]:
    """
    Compute a simple moving average over a list of numbers.

    Example:
        values = [1, 2, 3, 4], window_size = 2
        result = [1.5, 2.5, 3.5]

    Behavior:
        - If window_size <= 0, raise ValueError.
        - If window_size > len(values), return empty list.
    """
    if window_size <= 0:
        raise ValueError("window_size must be positive")

    n = len(values)
    if window_size > n:
        return []

    result: List[float] = []
    window_sum = sum(values[0:window_size])
    result.append(window_sum / window_size)

    for i in range(window_size, n):
        window_sum += values[i] - values[i - window_size]
        result.append(window_sum / window_size)

    return result

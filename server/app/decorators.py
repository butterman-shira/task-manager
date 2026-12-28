from functools import wraps
from time import perf_counter


def measure_time(func):
    @wraps(func)
    async def wrapper(*args, **kwargs):
        start = perf_counter()
        result = await func(*args, **kwargs)
        print(f"{func.__name__}: {(perf_counter() - start) * 1000:.1f} ms")
        return result

    return wrapper
import tracemalloc

from functools import wraps
from pathlib import Path
from time import perf_counter

report_path = Path(__file__).parent.parent.parent.parent.parent / "reports"


def benchmarking(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_t = perf_counter()
        tracemalloc.start()
        func(*args, **kwargs)
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        end_t = perf_counter()
        report_path.mkdir(parents=True, exist_ok=True)
        report_path.write_text(
            f"Function {func.__name__} took {end_t - start_t:.3f} seconds and took peak memory: {peak / 1024 ** 2:.4f} MiB",
            encoding="utf-8",
        )

    return wrapper

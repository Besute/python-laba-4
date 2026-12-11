from functools import wraps

from time import perf_counter
import tracemalloc

def benchmarking(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_t = perf_counter()
        tracemalloc.start()
        func(*args, **kwargs)
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        end_t = perf_counter()
        print(f"Function {func.__name__} took {end_t - start_t:.3f} seconds")
        print(f"Peak memory: {peak / 1024 ** 2:.4f} MiB")
    return wrapper
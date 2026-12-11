import tracemalloc

from datetime import datetime
from functools import wraps
from pathlib import Path
from textwrap import dedent
from time import perf_counter


def benchmarking(func):
    report_path = Path("reports") / f"{func.__name__}.md"

    @wraps(func)
    def wrapper(*args, **kwargs):
        start_t = perf_counter()
        tracemalloc.start()
        func(*args, **kwargs)
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        end_t = perf_counter()
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report = dedent(
            f"""
            # Benchmark Report

            ## General information

            | Parameter | Value |
            |---|---|
            | Function | `{func.__name__}` |
            | Date | {datetime.now():%Y-%m-%d %H:%M:%S} |

            ## Performance

            | Metric | Result |
            |---|---:|
            | Execution time | {end_t - start_t:.6f} s |
            | Peak memory | {peak / 1024 ** 2:.4f} MiB |

            ---
        """
        ).strip()
        report_path.write_text(
            report,
            encoding="utf-8",
        )

    return wrapper

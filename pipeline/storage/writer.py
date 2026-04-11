import uuid
from typing import Any

from shared.db import get_session
from pipeline.storage.models import ProfileStats


def write_profile_stats(run_id: uuid.UUID, dataset_name: str, stats: list[dict[str, Any]]) -> None:
    """
    Persist profiling results for one dataset run.

    Args:
        run_id:       Shared UUID for this DAG run — groups all column rows together.
        dataset_name: Name of the profiled dataset (e.g. "orders").
        stats:        List of per-column stat dicts produced by spark_profiler.py.
                      Each dict must contain the keys matching ProfileStats columns.
    """
    rows = [
        ProfileStats(
            run_id=run_id,
            dataset_name=dataset_name,
            column_name=col["column_name"],
            dtype=col["dtype"],
            row_count=col["row_count"],
            null_count=col["null_count"],
            null_pct=col["null_pct"],
            distinct_count=col.get("distinct_count"),
            mean=col.get("mean"),
            stddev=col.get("stddev"),
            min_value=col.get("min_value"),
            max_value=col.get("max_value"),
        )
        for col in stats
    ]

    with get_session() as session:
        session.add_all(rows)

    print(f"[writer] Wrote {len(rows)} rows for run_id={run_id}, dataset={dataset_name!r}")

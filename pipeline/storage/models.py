import uuid
from datetime import datetime, timezone

from sqlalchemy import (
    Column,
    DateTime,
    Float,
    Integer,
    String,
    Text,
)
from sqlalchemy.dialects.postgresql import UUID

from shared.db import Base


class ProfileStats(Base):
    """
    One row per column per profiling run.

    Written by: Spark profiler (pipeline)
    Read by:    LangGraph agent (agent/)

    Schema is a shared contract — do not change column names or types
    without agreeing with both owners (Vedant + Aditi).
    """

    __tablename__ = "profile_stats"

    # ── Identity ──────────────────────────────────────────────────────────────
    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    run_id = Column(
        UUID(as_uuid=True),
        nullable=False,
        index=True,
        comment="Groups all column rows from a single DAG run together.",
    )

    # ── Dataset / column metadata ─────────────────────────────────────────────
    dataset_name = Column(String(255), nullable=False, index=True)
    column_name = Column(String(255), nullable=False)
    dtype = Column(String(64), nullable=False, comment="Spark inferred data type, e.g. StringType, LongType.")

    # ── Profile statistics ────────────────────────────────────────────────────
    row_count = Column(Integer, nullable=False)
    null_count = Column(Integer, nullable=False)
    null_pct = Column(Float, nullable=False, comment="Fraction of nulls: null_count / row_count.")
    distinct_count = Column(Integer, nullable=True)

    # Numeric stats — null for non-numeric columns
    mean = Column(Float, nullable=True)
    stddev = Column(Float, nullable=True)
    min_value = Column(Text, nullable=True, comment="Stored as text to support numeric and string columns.")
    max_value = Column(Text, nullable=True, comment="Stored as text to support numeric and string columns.")

    # ── Audit ─────────────────────────────────────────────────────────────────
    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    def __repr__(self) -> str:
        return (
            f"<ProfileStats dataset={self.dataset_name!r} "
            f"column={self.column_name!r} run_id={self.run_id}>"
        )

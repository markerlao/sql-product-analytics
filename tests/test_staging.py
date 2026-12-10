from pathlib import Path

import pandas as pd
import pytest

from analytics.warehouse import Warehouse

ROOT = Path(__file__).resolve().parent.parent

ALLOWED = {"view", "cart", "remove_from_cart", "purchase"}


def test_dedupes_rows(warehouse_path):
    raw = pd.read_csv(ROOT / "seeds" / "sample_events.csv")
    expected = len(raw.drop_duplicates())
    assert expected == len(raw) - 2
    with Warehouse(warehouse_path) as wh:
        assert wh.row_count("stg_events") == expected


def test_event_types_are_allowed(warehouse_path):
    with Warehouse(warehouse_path) as wh:
        types = set(wh.query("select distinct event_type from stg_events")["event_type"])
    assert types <= ALLOWED


def test_event_at_is_timestamp(warehouse_path):
    with Warehouse(warehouse_path) as wh:
        df = wh.query("select event_at from stg_events")
    assert pd.api.types.is_datetime64_any_dtype(df["event_at"])
    assert df["event_at"].notna().all()


def test_row_count_rejects_bad_table_name(warehouse_path):
    with Warehouse(warehouse_path) as wh:
        with pytest.raises(ValueError):
            wh.row_count("events; drop table x")

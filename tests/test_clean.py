"""Tests for src/loanrisk/clean.py.

Run them with:  pytest -v
Two tests are written for you. Write the five marked TODO, one at a time, and run
pytest after each one.
"""

from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from hypothesis import given
from hypothesis import strategies as st

from loanrisk.clean import (
    clean,
    drop_invalid_rows,
    fill_missing,
    normalise_region,
)

INCOMING = Path(__file__).parent / "data" / "incoming_batch.csv"
EXPECTED_ROWS = 17  # TODO: replace with your number from `lab variant`


@pytest.fixture
def raw():
    """A tiny hand-made table: every row has one thing to clean."""
    return pd.DataFrame(
        {
            "age": [25, 150, 40, 33],
            "income": [50000.0, 60000.0, -100.0, np.nan],
            "employment_years": [2.0, np.nan, 10.0, 5.0],
            "region": [" NORTH ", "west", "Mars", "East"],
        }
    )


# Example 1: a unit test checks one small function with a known input.
def test_normalise_region_fixes_case_and_spaces(raw):
    out = normalise_region(raw)
    assert out["region"].tolist() == ["North", "West", "Unknown", "East"]


# Example 2: this week's real batch from the branches (personal to your roll number).
def test_clean_handles_incoming_batch():
    out = clean(pd.read_csv(INCOMING))
    assert len(out) > 0
    assert out[["age", "income", "employment_years"]].notna().all().all()


# TODO 1: drop_invalid_rows(raw) keeps 2 rows, and every age left is between 18 and 100.
def test_drop_invalid_rows_removes_bad_age_and_income(raw):
    out = drop_invalid_rows(raw)
    assert len(out) == 2
    assert out["age"].between(18, 100).all()


# TODO 2: after fill_missing(raw), income and employment_years have no missing value.
def test_fill_missing_leaves_no_nulls(raw):
    out = fill_missing(raw)
    assert out["income"].notna().all()
    assert out["employment_years"].notna().all()


# TODO 3: keep a copy of raw, call clean(raw), then assert_frame_equal must pass.
def test_clean_does_not_modify_input(raw):
    copy = raw.copy()
    clean(raw)
    pd.testing.assert_frame_equal(raw, copy)


# TODO 4: after clean() of incoming batch: ages 18-100, income >= 0, expected row count.
def test_incoming_batch_rows_are_valid():
    out = clean(pd.read_csv(INCOMING))
    assert out["age"].between(18, 100).all()
    assert (out["income"] >= 0).all()
    assert len(out) == EXPECTED_ROWS


# TODO 5: property test with Hypothesis.
@given(st.lists(st.text(max_size=12), min_size=1, max_size=30))
def test_region_is_always_valid(regions):
    df = pd.DataFrame({"region": regions})
    out = normalise_region(df)
    valid = {"North", "South", "East", "West", "Central", "Unknown"}
    assert set(out["region"]).issubset(valid)

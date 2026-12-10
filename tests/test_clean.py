"""Tests for the cleaning steps, using a few hand-made rows instead of the real files."""
import pandas as pd
import pytest

from src.clean import add_derived_columns, add_quality_flags, clean, remove_duplicates


@pytest.fixture
def sample():
    return pd.DataFrame({
        "transaction_id": ["a", "a", "b", "c", "d", "e"],
        "price": [250_000, 250_000, 1, 900_000, 50_000_000, 300_000],
        "date_of_transfer": pd.to_datetime(
            ["2024-03-20", "2024-03-20", "2024-05-01", "2023-11-15", "2024-01-02", "2024-07-07"]),
        "postcode": [" sw1a 1aa", " sw1a 1aa", "M1 2AB", None, "E14 5AB", "LS1 4DY"],
        "property_type": ["F", "F", "F", "D", "O", "T"],
        "old_new": ["N", "N", "N", "Y", "N", "N"],
        "duration": ["L", "L", "L", "F", "F", "F"],
        "town_city": ["LONDON", "LONDON", "MANCHESTER", "LONDON", "LONDON", "LEEDS"],
        "district": ["CITY OF WESTMINSTER"] * 2 + ["MANCHESTER", "CAMDEN", "TOWER HAMLETS", "LEEDS"],
        "county": ["GREATER LONDON"] * 2 + ["GREATER MANCHESTER", "GREATER LONDON",
                                            "GREATER LONDON", "WEST YORKSHIRE"],
        "ppd_category": ["A", "A", "A", "A", "B", "B"],
    })


def test_remove_duplicates_keeps_one_row_per_transaction(sample):
    result = remove_duplicates(sample)
    assert len(result) == 5
    assert result["transaction_id"].is_unique


def test_remove_duplicates_does_not_change_input(sample):
    remove_duplicates(sample)
    assert len(sample) == 6


def test_clean_standardises_postcode(sample):
    result, _ = clean(sample)
    assert result.loc[result["transaction_id"] == "a", "postcode"].item() == "SW1A 1AA"


def test_derived_columns(sample):
    result = add_derived_columns(sample.assign(postcode=sample["postcode"].str.strip().str.upper()))
    first = result.iloc[0]
    assert first["year"] == 2024
    assert first["month"] == pd.Timestamp("2024-03-01")
    assert first["postcode_district"] == "SW1A"
    assert first["property_type_desc"] == "Flat/Maisonette"
    assert first["is_london"]
    assert not result.iloc[2]["is_london"]
    assert result.iloc[3]["is_new_build"]


def test_quality_flags(sample):
    result = add_quality_flags(sample).set_index("transaction_id")
    # £1 category A flat: market sale, but below the minimum price
    assert result.loc["b", "is_market_sale"].all()
    assert result.loc["b", "below_min_price"].all()
    assert not result.loc["b", "in_price_analysis"].all()
    # missing postcode is flagged but the sale still counts
    assert result.loc["c", "missing_postcode"]
    assert result.loc["c", "in_price_analysis"]
    # type O and category B are excluded from price analysis
    assert not result.loc["d", "in_price_analysis"]
    assert not result.loc["e", "in_price_analysis"]


def test_clean_stats_add_up(sample):
    result, stats = clean(sample)
    assert stats["rows_loaded"] == 6
    assert stats["duplicates_removed"] == 1
    assert stats["rows_out"] == len(result) == 5
    assert stats["in_price_analysis"] == 2

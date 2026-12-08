"""Focused tests for extract_amounts year-vs-money filtering."""
from parser import extract_amounts


def test_plus_emoji_keeps_year_like_amount():
    assert extract_amounts("深圳会所 ➕ 2000") == [2000]


def test_plus_hanzi_keeps_year_like_amount():
    assert extract_amounts("深圳会所 加 2000") == [2000]


def test_minus_hanzi_keeps_year_like_amount():
    assert extract_amounts("减 2000") == [-2000]


def test_iso_date_does_not_yield_year_as_amount():
    assert extract_amounts("2024-01-01") == []


def test_chinese_date_does_not_yield_year_as_amount():
    assert extract_amounts("2024年1月1日") == []


def test_chinese_date_with_signed_amount_keeps_only_amount():
    assert extract_amounts("2024年1月1日 +300") == [300]


def test_currency_prefixed_year_like_amount():
    assert extract_amounts("￥2000") == [2000]


def test_ascii_minus_year_like_amount():
    assert extract_amounts("深圳会所 - 2000") == [-2000]

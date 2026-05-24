import pandas as pd
import pytest

from source.services.normalizers import normalize_binance_klines


@pytest.mark.parametrize(
    "raw_input,expected_rows",
    [
        (
            [
                [
                    1000,
                    "10",
                    "12",
                    "9",
                    "11",
                    "100",
                    2000,
                    "500",
                    10,
                    "50",
                    "250",
                    "0",
                ]
            ],
            1,
        ),
        (
            [],
            0,
        ),
    ],
)
def test_normalize_binance_klines(raw_input, expected_rows):
    df = normalize_binance_klines(raw_input)

    assert isinstance(df, pd.DataFrame)
    assert len(df) == expected_rows
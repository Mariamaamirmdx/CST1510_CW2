import pandas as pd

from app_model.ai import ask_ai, build_data_summary


def test_summary_has_row_count():
    assert "2 rows" in build_data_summary(pd.DataFrame({"area": [1, 2]}))


def test_no_key_does_not_crash():
    assert "No API key" in ask_ai("hi", pd.DataFrame({"area": [1]}))
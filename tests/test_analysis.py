import pandas as pd
import pytest

from datalens import analyze_dataframe, remove_duplicates


def test_report_includes_shape_missing_values_and_duplicates():
    frame = pd.DataFrame({"name": ["Ada", "Lin", "Lin"], "score": [10, None, None]})
    report = analyze_dataframe(frame)
    assert report["rows"] == 3
    assert report["columns"] == 2
    assert report["duplicate_rows"] == 1
    assert report["missing_cells"] == 2


def test_empty_dataframe_has_zero_missing_percentage():
    report = analyze_dataframe(pd.DataFrame())
    assert report["rows"] == 0
    assert report["missing_percent"] == 0.0


def test_remove_duplicates_keeps_first_and_does_not_change_input():
    frame = pd.DataFrame({"value": [1, 1, 2]})
    cleaned = remove_duplicates(frame)
    assert cleaned["value"].tolist() == [1, 2]
    assert len(frame) == 3


def test_non_dataframe_input_is_rejected():
    with pytest.raises(TypeError):
        analyze_dataframe([1, 2, 3])

import pandas as pd

from feedback_prioritizer.report import markdown_table, roadmap_lines


def test_markdown_table_has_header_divider_and_rows():
    table = markdown_table(pd.DataFrame({"a": [1], "b": ["x"]}))
    assert table.splitlines() == ["| a | b |", "| --- | --- |", "| 1 | x |"]


def test_roadmap_splits_into_now_next_later():
    scored = pd.DataFrame({"theme": ["A", "B", "C", "D", "E"]})
    text = "\n".join(roadmap_lines(scored))
    assert "**Now:** A, B" in text
    assert "**Next:** C, D" in text
    assert "**Later:** E" in text


def test_roadmap_handles_short_lists():
    text = "\n".join(roadmap_lines(pd.DataFrame({"theme": ["A"]})))
    assert "**Now:** A" in text
    assert "**Later:** nothing yet" in text

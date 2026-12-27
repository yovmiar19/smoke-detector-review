"""Gate tests for the smoke detector review entry."""

from main import LINE, check


def test_line_passes_gate():
    check(LINE)


def test_line_is_one_line_under_180():
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE
    assert LINE == LINE.strip()


def test_line_is_detector_review():
    for detail in ("One star", "blackened chicken", "fire drill", "review"):
        assert detail in LINE


if __name__ == "__main__":
    test_line_passes_gate()
    test_line_is_one_line_under_180()
    test_line_is_detector_review()
    print(f"all tests passed ({len(LINE)} chars)")

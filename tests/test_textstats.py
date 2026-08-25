from textstats import compute_stats


def test_basic_text():
    stats = compute_stats("hello world\nsecond line")
    assert stats["lines"] == 2
    assert stats["words"] == 4
    assert stats["chars"] == 23


def test_single_word():
    stats = compute_stats("hello")
    assert stats["lines"] == 1
    assert stats["words"] == 1
    assert stats["chars"] == 5

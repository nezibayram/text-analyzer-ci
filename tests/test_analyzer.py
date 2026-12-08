from src.analyzer import count_words, reverse_text


def test_count_words():
    assert count_words("Hallo GitHub CI/CD") == 3
    assert count_words("") == 0


def test_reverse_text():
    assert reverse_text("Python") == "nohtyP"

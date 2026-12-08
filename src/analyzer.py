def count_words(text: str) -> int:
    if not text or not text.strip():
        return 0
    return len(text.split())


def reverse_text(text: str) -> str:
    return text[::-1]

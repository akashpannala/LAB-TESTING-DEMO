import random


def random_hex(length: int = 8) -> str:
    alphabet = "0123456789abcdef"
    return "".join(random.choice(alphabet) for _ in range(length))


def shuffle_items(items: list[str]) -> list[str]:
    copied = list(items)
    random.shuffle(copied)
    return copied

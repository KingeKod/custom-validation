import random
from typing import Optional


def get_score(
    phone: Optional[str] = None,
    email: Optional[str] = None,
    birthday: Optional[str] = None,
    gender: Optional[int] = None,
    first_name: Optional[str] = None,
    last_name: Optional[str] = None,
) -> float:
    score: float = 0.0

    if phone:
        score += 1.5

    if email:
        score += 1.5

    if birthday and gender is not None:
        score += 1.5

    if first_name and last_name:
        score += 0.5

    return score


def get_interests(cid: int) -> list[str]:
    interests = [
        "cars",
        "pets",
        "travel",
        "hi-tech",
        "sport",
        "music",
        "books",
        "tv",
        "cinema",
        "geek",
        "otus",
    ]

    return random.sample(interests, 2)

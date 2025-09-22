import string
import datetime
import random

def randstr(char: str, length: int) -> str:
    result = ""
    for _ in range(length):
        result += random.choice(char)
    return result

def randdate(a: datetime.date, b: datetime.date) -> datetime.date:
    return a + datetime.timedelta(days=random.randrange((b - a).days))

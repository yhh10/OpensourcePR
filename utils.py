def add(a: int, b: int) -> int:
    return a + b


def subtract(a: int, b: int) -> int:
    return a - b


def multiply(a: int, b: int) -> int:
    return a * b


def divide(a: int, b: int) -> float:
    # TODO: b가 0일 때 예외 처리 필요
    return a / b


def reverse_text(text: str) -> str:
    return text[::-1]
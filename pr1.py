"""PR 1 연습: 나눗셈 및 평균 계산 예외 처리"""


def safe_divide(a: float, b: float) -> float:
    # TODO [PR 1]: b가 0일 때 ZeroDivisionError 대신 ValueError("0으로 나눌 수 없습니다.")를 발생시키세요.
    return a / b


def average(numbers: list[float]) -> float:
    # TODO [PR 1]: 빈 리스트([])가 들어왔을 때 ValueError("빈 리스트의 평균을 구할 수 없습니다.")를 발생시키세요.
    return sum(numbers) / len(numbers)


if __name__ == "__main__":
    print("10 / 2 =", safe_divide(10, 2))
    print("평균 [80, 90, 100] =", average([80, 90, 100]))
"""PR 3 연습: 입력값 검증 로직 보완"""


def is_valid_port(port: int) -> bool:
    """유효한 TCP/UDP 포트(1~65535)인지 확인합니다."""
    # TODO [PR 3]: bool 타입(True/False는 int의 하위 클래스)이 들어오는 예외 케이스도 막아보세요.
    return isinstance(port, int) and 1 <= port <= 65535


def check_password_strength(password: str) -> str:
    """
    8자 이상, 영문/숫자 포함 여부를 검사해 'WEAK', 'MEDIUM', 'STRONG' 중 하나를 반환하세요.
    """
    # TODO [PR 3]: 길이와 문자 종류 조건을 세분화해 구현해 보세요.
    if len(password) < 8:
        return "WEAK"
    return "MEDIUM"


if __name__ == "__main__":
    print("포트 8080 유효성:", is_valid_port(8080))
    print("비밀번호 'test1234' 강도:", check_password_strength("test1234"))
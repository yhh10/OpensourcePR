"""PR 2 연습: 접속 로그 파싱 기능 구현"""


def parse_access_log(line: str) -> dict[str, str]:
    """
    예시 입력: '192.168.0.10 GET /api/health 200'
    반환 형식: {'ip': '192.168.0.10', 'method': 'GET', 'path': '/api/health', 'status': '200'}
    """
    # TODO [PR 2]: 공백 기준으로 분리해 딕셔너리로 반환하고, 형식이 잘못되면 ValueError를 발생시키세요.
    parts = line.strip().split()
    return {
        "ip": parts[0] if len(parts) > 0 else "",
        "method": parts[1] if len(parts) > 1 else "",
        "path": parts[2] if len(parts) > 2 else "",
        "status": parts[3] if len(parts) > 3 else "",
    }


if __name__ == "__main__":
    sample = "127.0.0.1 GET /login 200"
    print("파싱 결과:", parse_access_log(sample))
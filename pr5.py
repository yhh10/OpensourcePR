"""PR 5 연습: 리포트 출력 포맷 및 충돌(Conflict) 테스트"""

REPORT_HEADER = "=== PRACTICE SUMMARY ==="


def format_summary(pr_number: int, title: str, status: str) -> str:
    # TODO [PR 5]: 원본(main)과 작업 브랜치에서 이 반환 문자열 형식을 다르게 수정해 충돌을 만들어 보세요.
    return f"{REPORT_HEADER}\nPR #{pr_number}: {title} [{status}]"


if __name__ == "__main__":
    print(format_summary(5, "충돌 테스트", "OPEN"))
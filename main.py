from pr1 import average, safe_divide
from pr2 import parse_access_log
from pr3 import check_password_strength, is_valid_port
from pr4 import add_task, mark_done
from pr5 import format_summary

### main.py 에 주석추가

def run_pr1_demo() -> None:
    print("[PR 1] 나눗셈 및 평균")
    print("  10 / 2 =", safe_divide(10, 2))
    print("  평균 [80, 90, 100] =", average([80, 90, 100]))


def run_pr2_demo() -> None:
    print("[PR 2] 접속 로그 파싱")
    sample = "127.0.0.1 GET /login 200"
    print(" ", parse_access_log(sample))


def run_pr3_demo() -> None:
    print("[PR 3] 입력값 검증")
    print("  포트 8080 유효성:", is_valid_port(8080))
    print("  비밀번호 강도:", check_password_strength("test1234"))


def run_pr4_demo() -> None:
    print("[PR 4] 작업 목록 관리")
    tasks: list[dict] = []
    tasks = add_task(tasks, "PR 실습 진행하기")
    tasks = mark_done(tasks, 1)
    print(" ", tasks)


def run_pr5_demo() -> None:
    print("[PR 5] 리포트 출력")
    print(format_summary(5, "충돌 및 병합 테스트", "OPEN"))


def main() -> None:
    print("=== GitHub PR Practice Runner ===\n")
    run_pr1_demo()
    print()
    run_pr2_demo()
    print()
    run_pr3_demo()
    print()
    run_pr4_demo()
    print()
    run_pr5_demo()


if __name__ == "__main__":
    main()
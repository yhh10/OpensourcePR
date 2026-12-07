"""PR 4 연습: 간단한 작업 목록 관리 함수 구현"""


def add_task(tasks: list[dict], title: str) -> list[dict]:
    """새 작업({'id': ..., 'title': ..., 'done': False})을 추가한 새 리스트를 반환합니다."""
    # TODO [PR 4]: title이 공백뿐이면 ValueError를 발생시키고, id를 1부터 순차 부여해 보세요.
    new_task = {"id": len(tasks) + 1, "title": title.strip(), "done": False}
    return [*tasks, new_task]


def mark_done(tasks: list[dict], task_id: int) -> list[dict]:
    """해당 task_id의 done 상태를 True로 바꾼 새 리스트를 반환합니다."""
    # TODO [PR 4]: 일치하는 task_id가 없을 때의 동작을 명확히 정리해 보세요.
    updated = []
    for task in tasks:
        if task["id"] == task_id:
            updated.append({**task, "done": True})
        else:
            updated.append(task)
    return updated


if __name__ == "__main__":
    my_tasks: list[dict] = []
    my_tasks = add_task(my_tasks, "PR 4 브랜치 생성하기")
    my_tasks = mark_done(my_tasks, 1)
    print("현재 작업:", my_tasks)
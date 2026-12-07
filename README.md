# GitHub PR Practice Repository

GitHub 협업 워크플로우(**Fork → Clone → Branch → Commit → Push → Pull Request → Merge**)를 연습하기 위한 테스트용 저장소입니다.

---

## 📌 프로젝트 개요

* **목적:** 외부 저장소 기여(Fork & PR) 및 코드 리뷰 과정 실습
* **대상:** Git/GitHub 기본 명령어 및 브랜치 전략 학습자
* **브랜치 규칙:**
  * `main`: 배포 및 최종 병합 기준 브랜치 (직접 커밋 지양)
  * `docs/*`: 문서 및 README 수정
  * `feat/*`: 새로운 항목 또는 가이드 추가
  * `fix/*`: 오타 및 잘못된 명령어 수정

---

## 🚀 PR 실습 순서

### 1. github에서 ISSUE를 생성합니다. (Github웹 -> Issue 탭 -> New Issue)
    - Title :
    - Description
    - 생성된 이슈 번호 : (ex) #1

    생성된 이슈 번호를 확인합니다.


### 2. 우측 상단의 **Fork** 버튼을 눌러 본인 계정으로 저장소를 복제합니다.
![]


### 3. 복제한 본인 저장소를 로컬로 **Clone** 합니다.
```bash
   git clone https://github.com/<본인_아이디>/<저장소_이름>.git
   cd <저장소_이름>
```


### 4. 작업용 브랜치를 만들고 이동합니다.
```bash
    git checkout -b fix/.. 
    git checkout -b feat/..
    git checkout -b docs/.. 
```


### 5. 아무 파일의 내용을 수정한 뒤 commit 및 push 합니다.
```bash
    git add .
    git commit -m ""
    git push origin {branch_name}
```

### 6. github 에서 Compare & pull reqeust 를 합니다.
    PR의 본문에 Close #IssueNum 을 입력합니다.
    IssueNum은 Issue 생성 시, 확인한 번호입니다.
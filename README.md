# vibe-todo

터미널에서 쓰는 간단한 할 일 관리 프로그램입니다.
할 일을 추가하고, 완료로 표시하고, 지우고, 검색할 수 있습니다.
목록은 [rich](https://github.com/Textualize/rich) 라이브러리를 써서 색이 들어간 표로 보여 줍니다.

## 기능

프로그램을 실행하면 아래 메뉴가 나옵니다. 5번(종료)을 고를 때까지 메뉴가 다시 나옵니다.

| 번호 | 메뉴 | 설명 |
|---|---|---|
| 1 | 목록 보기 | 전체 할 일을 번호·상태·할 일 세 칸짜리 표로 보여 줍니다. 완료한 일은 초록색 "완료"로 나옵니다. |
| 2 | 추가 | 새 할 일을 추가합니다. |
| 3 | 완료 | 번호를 입력하면 그 할 일을 완료로 표시합니다. |
| 4 | 삭제 | 번호를 입력하면 그 할 일을 지웁니다. |
| 5 | 종료 | 프로그램을 끝냅니다. |
| 6 | 검색 | 제목에 검색어가 들어간 할 일만 보여 줍니다. 영어 대문자와 소문자는 구분하지 않습니다. |

- 할 일은 `main.py`와 같은 폴더의 `todos.json` 파일에 저장됩니다. 프로그램을 껐다 켜도 그대로 남아 있습니다.
- 추가·완료·삭제를 할 때마다 바로 저장됩니다.

## 설치와 실행

이 프로젝트는 파이썬 패키지 관리 도구 [uv](https://docs.astral.sh/uv/)를 사용합니다.
파이썬 3.15 이상이 필요한데, uv가 알맞은 파이썬 버전을 알아서 준비해 줍니다.

### 1. uv 설치

uv가 없다면 먼저 설치합니다.

- Windows (PowerShell)

  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```

- macOS / Linux

  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```

### 2. 코드 내려받기

```bash
git clone https://github.com/woody-coding/vibe-todo.git
cd vibe-todo
```

### 3. 실행

```bash
uv run main.py
```

처음 실행하면 uv가 필요한 패키지(`rich`)를 자동으로 설치한 뒤 프로그램을 시작합니다.
미리 설치만 해 두고 싶다면 `uv sync`를 실행하면 됩니다.

## 파일 구성

| 파일 | 내용 |
|---|---|
| `main.py` | 프로그램 코드 전체 |
| `pyproject.toml`, `uv.lock` | 사용하는 패키지와 버전 기록 |
| `todos.json` | 할 일 데이터. 프로그램이 처음 저장할 때 만들어지며, Git에는 올리지 않습니다. |

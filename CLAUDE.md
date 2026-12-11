# CLAUDE.md

이 파일은 Claude Code(claude.ai/code)가 이 저장소에서 코드 작업을 할 때 참고할 안내를 담고 있습니다.

## 작업 규칙

- 사용자는 코딩 초보자입니다. 설명은 쉬운 한국어로 합니다.
- 코드에는 한국어 주석을 답니다.
- 새 패키지를 설치하기 전에 왜 필요한지 먼저 설명합니다.
- 파이썬 실행은 `uv run`을, 패키지 설치는 `uv add`를 사용합니다.
- 사용자 입력을 받는 프로그램(`input()` 등)은 직접 실행하지 않고, 사용자가 실행할 명령만 알려 줍니다.
- 커밋 메시지는 한국어로, 무엇을 했는지 한 줄로 씁니다. `Co-Authored-By` 같은 줄은 붙이지 않습니다.
- 기능이 완성되고 동작을 확인하면, 커밋할지 사용자에게 먼저 물어봅니다.

## 프로젝트 상태

터미널에서 쓰는 할 일 관리 프로그램입니다. 코드는 모두 `main.py` 하나에 들어 있습니다. 테스트, 린터, 포매터는 아직 없고, `README.md`는 비어 있습니다.

`--no-package`로 만들었기 때문에 설치용 패키지가 아니라 애플리케이션입니다. `pyproject.toml`에 `[build-system]`이 없고 `src/` 구조도 없으므로, 모듈은 프로젝트 루트에서 바로 import합니다.

## 기능

- 메뉴: 1. 목록 보기, 2. 추가, 3. 완료, 4. 삭제, 5. 종료. 5번을 고를 때까지 메뉴를 반복해서 보여 줍니다.
- 목록은 `rich`의 `Table`을 써서 번호·상태·할 일 세 칸짜리 표로 보여 줍니다. 완료된 할 일의 상태는 초록색 "완료", 아직 안 한 일은 "미완료"로 나옵니다.
- 제목은 `rich.markup.escape`로 감싸서 출력합니다. 제목의 `[ ]`를 rich가 색깔 표시로 읽지 않게 하려는 것입니다.
- 완료·삭제할 때는 화면에 1부터 매긴 번호를 받습니다. 숫자가 아니거나 없는 번호, 빈 제목은 안내 문구만 보여 주고 넘어갑니다.

## 파일 구조

- `main.py`: 프로그램 전체. `load_todos`/`save_todos`(파일 읽기·쓰기), `show_menu`, `show_todos`(표 출력), `add_todo`, `choose_todo`(번호 입력과 검사), `complete_todo`, `delete_todo`, `main`(메뉴 반복).
- `todos.json`: 할 일 데이터 파일. 프로그램이 만듭니다.
- `pyproject.toml`, `uv.lock`: 의존성 기록. 외부 패키지는 `rich` 하나입니다.

## 데이터 저장 방식 (`todos.json`)

- 위치는 실행한 폴더가 아니라 `main.py`가 있는 폴더입니다(`Path(__file__).parent / "todos.json"`).
- 형식은 할 일 객체의 리스트입니다. 한글이 그대로 보이게 `ensure_ascii=False`, `indent=2`, UTF-8로 저장합니다.

  ```json
  [
    {"title": "우유 사기", "done": true}
  ]
  ```

- 시작할 때 `load_todos()`로 불러옵니다. 파일이 없으면 빈 목록으로 시작합니다.
- 추가·완료·삭제할 때마다 `save_todos()`로 목록 전체를 바로 다시 씁니다.
- 파일 형식이 깨져 있으면 시작할 때 `json.load`에서 오류가 나며 멈춥니다. 아직 따로 처리하지 않았습니다.

## 도구

모든 작업은 uv로 합니다. `pip`를 직접 호출하거나 가상환경을 수동으로 만들지 마세요. `.venv`는 처음 `uv run` / `uv add` / `uv sync`를 실행할 때 자동으로 만들어집니다.

- 앱 실행: `uv run main.py`
- 의존성 추가: `uv add <패키지>` (개발용만: `uv add --dev <패키지>`). `pyproject.toml`과 `uv.lock`이 함께 갱신됩니다.
- 잠금 파일 기준으로 설치: `uv sync`

Python 버전은 3.15로 고정되어 있습니다(`.python-version`, `requires-python = ">=3.15"`).

pytest로 테스트를 추가하면(`uv add --dev pytest`) 전체 테스트는 `uv run pytest`로, 테스트 하나는 `uv run pytest 경로/test_파일.py::test_이름`으로 실행합니다.

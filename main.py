# 할 일 관리 프로그램
# 할 일 목록은 todos.json 파일에 저장하고, 시작할 때 다시 불러옵니다.

import json  # 파이썬에 기본으로 들어 있는 모듈이라 따로 설치할 필요가 없습니다.
from pathlib import Path

# rich: 터미널에 색깔 글자와 표를 그려 주는 패키지 (uv add rich로 설치)
from rich.console import Console
from rich.markup import escape
from rich.table import Table

# 화면에 출력할 때 쓰는 rich의 콘솔 객체
console = Console()

# 저장 파일 위치: main.py가 있는 폴더 안의 todos.json
# (어느 폴더에서 실행하든 항상 같은 파일을 쓰도록 main.py 위치를 기준으로 합니다.)
TODO_FILE = Path(__file__).parent / "todos.json"


def load_todos():
    """todos.json에서 할 일 목록을 불러옵니다. 파일이 없으면 빈 목록을 돌려줍니다."""
    if not TODO_FILE.exists():
        return []

    with open(TODO_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_todos(todos):
    """할 일 목록을 todos.json에 저장합니다."""
    with open(TODO_FILE, "w", encoding="utf-8") as file:
        # ensure_ascii=False: 한글을 알아볼 수 있는 글자 그대로 저장합니다.
        # indent=2: 사람이 읽기 좋게 줄을 바꾸고 들여쓰기합니다.
        json.dump(todos, file, ensure_ascii=False, indent=2)


def show_menu():
    """메뉴를 화면에 보여 줍니다."""
    print()
    print("===== 할 일 관리 =====")
    print("1. 목록 보기")
    print("2. 추가")
    print("3. 완료")
    print("4. 삭제")
    print("5. 종료")
    print("6. 검색")


def print_table(numbered_todos, title):
    """(번호, 할 일) 묶음들을 번호, 상태, 할 일 세 칸짜리 표로 그립니다."""
    # 표를 만들고 칸(열) 제목을 정합니다.
    table = Table(title=title)
    table.add_column("번호", justify="right")
    table.add_column("상태", justify="center")
    table.add_column("할 일")

    for number, todo in numbered_todos:
        # 완료한 일은 초록색 "완료", 아직 안 한 일은 그냥 "미완료"로 표시합니다.
        # [green]...[/green]은 rich에서 글자를 초록색으로 칠하는 표시입니다.
        status = "[green]완료[/green]" if todo["done"] else "미완료"
        # escape: 제목에 [ ] 글자가 있어도 색깔 표시로 오해하지 않고 그대로 보여 줍니다.
        table.add_row(str(number), status, escape(todo["title"]))

    console.print(table)


def show_todos(todos):
    """할 일 목록 전체를 표로 보여 줍니다."""
    if not todos:
        print("할 일이 없습니다.")
        return

    # enumerate(..., start=1)로 1번부터 번호를 붙입니다.
    print_table(enumerate(todos, start=1), "할 일 목록")


def search_todos(todos):
    """검색어가 제목에 들어 있는 할 일만 골라서 보여 줍니다."""
    keyword = input("검색어를 입력하세요: ").strip()
    if not keyword:
        print("검색어가 비어 있습니다.")
        return

    # 번호는 전체 목록에서의 번호를 그대로 씁니다.
    # 그래야 검색 결과를 보고 그 번호로 바로 완료·삭제할 수 있습니다.
    # casefold(): 영어 대문자·소문자를 구분하지 않고 찾기 위해 씁니다.
    matches = [
        (number, todo)
        for number, todo in enumerate(todos, start=1)
        if keyword.casefold() in todo["title"].casefold()
    ]

    if not matches:
        print(f"'{keyword}'이(가) 들어간 할 일이 없습니다.")
        return

    # escape: 검색어에 [ ] 글자가 있어도 표 제목이 깨지지 않게 합니다.
    print_table(matches, f"'{escape(keyword)}' 검색 결과")


def add_todo(todos):
    """새 할 일을 목록에 추가합니다."""
    title = input("할 일 제목을 입력하세요: ").strip()
    if not title:
        print("제목이 비어 있어서 추가하지 않았습니다.")
        return

    # 할 일 하나는 제목(title)과 완료 여부(done)를 가진 딕셔너리입니다.
    todos.append({"title": title, "done": False})
    save_todos(todos)  # 바뀐 목록을 바로 저장합니다.
    print(f"'{title}'을(를) 추가했습니다.")


def choose_todo(todos, action):
    """사용자에게 번호를 입력받아, 목록에서의 위치(0부터 시작)를 돌려줍니다.
    잘못 입력하면 None을 돌려줍니다."""
    if not todos:
        print("할 일이 없습니다.")
        return None

    show_todos(todos)
    answer = input(f"{action}할 번호를 입력하세요: ").strip()

    # 숫자가 아닌 값을 입력한 경우
    if not answer.isdigit():
        print("숫자를 입력해 주세요.")
        return None

    number = int(answer)

    # 목록에 없는 번호를 입력한 경우
    if number < 1 or number > len(todos):
        print("없는 번호입니다.")
        return None

    # 화면의 번호는 1부터, 리스트의 위치는 0부터 시작하므로 1을 뺍니다.
    return number - 1


def complete_todo(todos):
    """고른 할 일을 완료로 표시합니다."""
    index = choose_todo(todos, "완료")
    if index is None:
        return

    todos[index]["done"] = True
    save_todos(todos)  # 바뀐 목록을 바로 저장합니다.
    print(f"'{todos[index]['title']}'을(를) 완료했습니다.")


def delete_todo(todos):
    """고른 할 일을 목록에서 지웁니다."""
    index = choose_todo(todos, "삭제")
    if index is None:
        return

    # pop은 항목을 지우면서 지운 항목을 돌려줍니다.
    removed = todos.pop(index)
    save_todos(todos)  # 바뀐 목록을 바로 저장합니다.
    print(f"'{removed['title']}'을(를) 삭제했습니다.")


def main():
    # 시작할 때 파일에서 할 일 목록을 불러옵니다. (파일이 없으면 빈 리스트)
    todos = load_todos()

    # 5번(종료)을 고를 때까지 계속 반복합니다.
    while True:
        show_menu()
        choice = input("메뉴 번호를 고르세요: ").strip()

        if choice == "1":
            show_todos(todos)
        elif choice == "2":
            add_todo(todos)
        elif choice == "3":
            complete_todo(todos)
        elif choice == "4":
            delete_todo(todos)
        elif choice == "5":
            print("프로그램을 종료합니다.")
            break  # 반복을 멈추고 빠져나갑니다.
        elif choice == "6":
            search_todos(todos)
        else:
            print("1부터 6 사이의 번호를 입력해 주세요.")


if __name__ == "__main__":
    main()

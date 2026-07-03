import sys
from pathlib import Path

VALID_STATUSES = ("未完成", "完成")


def read_todo_lines(file_path):
    with file_path.open("r", encoding="utf-8") as file:
        for line_number, raw_line in enumerate(file, start=1):
            line = raw_line.strip()
            if line:
                yield line_number, line


def parse_todo_status(line):
    for status in VALID_STATUSES:
        if line.startswith(status):
            content = line[len(status):].strip()
            return status, content, None
    return None, None, "不是以“完成”或“未完成”开头"


def add_todo_count(counts, status):
    counts["total"] += 1
    if status == "完成":
        counts["completed"] += 1
    elif status == "未完成":
        counts["unfinished"] += 1


def count_todos(file_path):
    counts = {"total": 0, "completed": 0, "unfinished": 0}
    invalid_lines = []

    for line_number, line in read_todo_lines(file_path):
        status, content, error = parse_todo_status(line)
        if error:
            invalid_lines.append((line_number, line, error))
        elif content:
            add_todo_count(counts, status)
        else:
            invalid_lines.append((line_number, line, "缺少待办内容"))

    return counts["total"], counts["completed"], counts["unfinished"], invalid_lines


def print_report(file_path, total, completed, unfinished, invalid_lines):
    print(f"待办文件：{file_path}")
    print(f"总条数：{total}")
    print(f"已完成条数：{completed}")
    print(f"未完成条数：{unfinished}")
    print(f"异常行数：{len(invalid_lines)}")

    if invalid_lines:
        print("异常行：")
        for line_number, line, reason in invalid_lines:
            print(f"  第 {line_number} 行：{line}（{reason}）")
    else:
        print("异常行：无")

    if total == 0 and not invalid_lines:
        print("没有待办内容。")


def main():
    file_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("todos.txt")

    if not file_path.exists():
        print(f"找不到待办文件：{file_path}")
        print("用法：python3 todo_count.py [待办文件路径]")
        return 1

    total, completed, unfinished, invalid_lines = count_todos(file_path)
    print_report(file_path, total, completed, unfinished, invalid_lines)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

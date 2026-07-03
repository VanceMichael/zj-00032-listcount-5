import sys
from pathlib import Path

VALID_STATUSES = ("完成", "未完成")


def count_todos(file_path):
    total = 0
    completed = 0
    unfinished = 0
    invalid_lines = []

    with file_path.open("r", encoding="utf-8") as file:
        for line_number, raw_line in enumerate(file, start=1):
            line = raw_line.strip()
            if not line:
                continue

            if line.startswith("未完成"):
                content = line[len("未完成"):].strip()
                if content:
                    total += 1
                    unfinished += 1
                else:
                    invalid_lines.append((line_number, line, "缺少待办内容"))
            elif line.startswith("完成"):
                content = line[len("完成"):].strip()
                if content:
                    total += 1
                    completed += 1
                else:
                    invalid_lines.append((line_number, line, "缺少待办内容"))
            else:
                invalid_lines.append((line_number, line, "不是以“完成”或“未完成”开头"))

    return total, completed, unfinished, invalid_lines


def main():
    file_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("todos.txt")

    if not file_path.exists():
        print(f"找不到待办文件：{file_path}")
        print("用法：python3 todo_count.py [待办文件路径]")
        return 1

    total, completed, unfinished, invalid_lines = count_todos(file_path)

    print(f"待办文件：{file_path}")
    print(f"总条数：{total}")
    print(f"已完成条数：{completed}")
    print(f"未完成条数：{unfinished}")
    print(f"格式不对行数：{len(invalid_lines)}")

    if invalid_lines:
        print("格式不对的行：")
        for line_number, line, reason in invalid_lines:
            print(f"  第 {line_number} 行：{line}（{reason}）")
    else:
        print("格式不对的行：无")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

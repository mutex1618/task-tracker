import argparse
from pathlib import Path

from task import Task

path = Path("data.json")
if not path.exists():
    path.write_text("{}", encoding="utf-8")
t=Task(path)
operatations=["add","delete","update","mark","list"]
parser = argparse.ArgumentParser()
parser.add_argument("command")
parser.add_argument("arguments", nargs="*")
args = parser.parse_args()
operation=args.command
if operation in operatations:
    if operation == "add":
        t.add(args.arguments)
    elif operation == "delete":
        t.delete(args.arguments)
    elif operation=="list":
        t.list(args.arguments)
    elif operation == "mark":
        t.mark(args.arguments)
    elif operation=="update":
        t.update(args.arguments)
else:
    print ("command not defined.")




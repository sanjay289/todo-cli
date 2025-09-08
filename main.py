
import argparse, csv
from todo import Store

def cmd_add(args):
    store = Store()
    task = store.add(args.text)
    print(f"Added #{task.id}: {task.text}")

def cmd_list(args):
    store = Store()
    if args.all:
        tasks = store.list(include_done=None)
    elif args.done:
        tasks = store.list(include_done=True)
    elif args.pending:
        tasks = store.list(include_done=False)
    else:
        tasks = store.list(include_done=None)
    if not tasks:
        print("No tasks.")
        return
    print(f"{'ID':<4} {'S':<1}  TEXT")
    print("-"*60)
    for t in tasks:
        s = "✓" if t.done else "·"
        print(f"{t.id:<4} {s:<1}  {t.text}")

def cmd_done(args):
    store = Store()
    t = store.mark_done(args.id)
    print(f"Marked done #{t.id}: {t.text}")

def cmd_rm(args):
    store = Store()
    t = store.remove(args.id)
    print(f"Removed #{t.id}: {t.text}")

def cmd_clear(args):
    store = Store()
    confirm = input("This will remove ALL tasks. Type 'yes' to confirm: ")
    if confirm.strip().lower() == 'yes':
        store.clear()
        print("All tasks cleared.")
    else:
        print("Aborted.")

def cmd_export(args):
    store = Store()
    tasks = store.list(include_done=None)
    if not tasks:
        print("No tasks to export.")
        return
    with open(args.path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(["id", "text", "done", "created_at", "done_at"])
        for t in tasks:
            writer.writerow([t.id, t.text, t.done, t.created_at, t.done_at])
    print(f"Exported {len(tasks)} tasks to {args.path}")

def build_parser():
    p = argparse.ArgumentParser(description="Simple Python CLI To-Do List")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_add = sub.add_parser("add", help="Add a new task")
    p_add.add_argument("text", help="Task description in quotes")
    p_add.set_defaults(func=cmd_add)

    p_ls = sub.add_parser("ls", help="List tasks")
    p_ls.add_argument("--all", action="store_true", help="Show all tasks")
    p_ls.add_argument("--done", action="store_true", help="Show only completed tasks")
    p_ls.add_argument("--pending", action="store_true", help="Show only pending tasks")
    p_ls.set_defaults(func=cmd_list)

    p_list = sub.add_parser("list", help="List tasks (alias of ls)")
    p_list.add_argument("--all", action="store_true")
    p_list.add_argument("--done", action="store_true")
    p_list.add_argument("--pending", action="store_true")
    p_list.set_defaults(func=cmd_list)

    p_do = sub.add_parser("do", help="Mark a task as done")
    p_do.add_argument("id", type=int)
    p_do.set_defaults(func=cmd_done)

    p_done = sub.add_parser("done", help="Mark a task as done (alias)")
    p_done.add_argument("id", type=int)
    p_done.set_defaults(func=cmd_done)

    p_rm = sub.add_parser("rm", help="Remove a task by id")
    p_rm.add_argument("id", type=int)
    p_rm.set_defaults(func=cmd_rm)

    p_del = sub.add_parser("del", help="Remove a task by id (alias)")
    p_del.add_argument("id", type=int)
    p_del.set_defaults(func=cmd_rm)

    p_clear = sub.add_parser("clear", help="Remove ALL tasks")
    p_clear.set_defaults(func=cmd_clear)

    p_export = sub.add_parser("export", help="Export tasks to CSV")
    p_export.add_argument("path", help="Output CSV path (e.g., tasks.csv)")
    p_export.set_defaults(func=cmd_export)

    return p

def main():
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()


# todo-cli

A simple, zero-dependency Python command-line to-do list that stores tasks in `tasks.json` (in the project folder).

## Quick Start

```bash
# 1) Create & activate a venv (optional but recommended)
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# Linux/macOS/Termux
source .venv/bin/activate

# 2) Run
python main.py add "Buy milk"
python main.py add "Finish portfolio case study"
python main.py ls
python main.py do 1
python main.py rm 2
python main.py export tasks.csv
```

## Commands

- `add "task text"` — Add a new task
- `ls` or `list` — List tasks (supports `--all`, `--done`, `--pending`)
- `do <id>` or `done <id>` — Mark a task as done
- `rm <id>` or `del <id>` — Remove a task by id
- `clear` — Remove **all** tasks (asks for confirmation)
- `export <path.csv>` — Export tasks to CSV

## Data File

- Tasks are saved in `tasks.json` next to the script.
- You can commit this file to Git if you want to share the current list, or add it to `.gitignore` to keep it local.

## Example

```bash
python main.py add "Read 10 pages"
python main.py add "Walk 20 minutes"
python main.py ls --pending
python main.py do 1
python main.py ls --done
python main.py export tasks.csv
```

## Pushing to GitHub (one-time setup)

```bash
# Inside the project folder
git init
git add .
git commit -m "feat: minimal Python CLI todo app"
# Create an empty repo on GitHub named: todo-cli
# Then set the origin (replace USERNAME)
git remote add origin https://github.com/USERNAME/todo-cli.git
git branch -M main
git push -u origin main
```

### Using GitHub CLI (optional)

```bash
# If you have GitHub CLI installed and authenticated:
gh repo create todo-cli --public --source=. --remote=origin --push
```

## Tested With

- Python 3.9–3.12 on Windows, Linux, and Termux/Android.
- No external dependencies.
```
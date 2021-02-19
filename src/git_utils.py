"""
Day 007 - AI Git Commit Writer
src/git_utils.py

Subprocess wrappers to interact with git and extract diffs.
"""

import subprocess
import sys

def run_cmd(cmd: list[str]) -> str:
    """Helper to run a shell command and return its output."""
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"Error running command '{' '.join(cmd)}':")
        print(e.stderr.strip())
        return ""
    except FileNotFoundError:
        print("Error: 'git' command not found. Please ensure Git is installed.")
        sys.exit(1)

def get_staged_diff() -> str:
    """Gets the currently staged changes."""
    return run_cmd(["git", "diff", "--staged"])

def has_unstaged_changes() -> bool:
    """Checks if there are modified but unstaged files."""
    out = run_cmd(["git", "status", "--porcelain"])
    # Any line starting with a space or 'M', followed by 'M' or '?' indicates unstaged changes
    for line in out.splitlines():
        if len(line) >= 2 and line[1] in ('M', 'D', '?', 'A', 'U'):
            return True
    return False

def commit_changes(message: str) -> bool:
    """Executes the git commit command with the given message."""
    print(f"\nExecuting: git commit -m \"{message}\"")
    try:
        subprocess.run(
            ["git", "commit", "-m", message],
            check=True
        )
        return True
    except subprocess.CalledProcessError:
        return False

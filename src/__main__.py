"""
Day 007 - AI Git Commit Writer
src/__main__.py

CLI Entry point using sys.argv for interactive commit message selection.
"""

import sys

from .git_utils import get_staged_diff, has_unstaged_changes, commit_changes
from .commit_writer import generate_commit_options

def main():
    if "-h" in sys.argv or "--help" in sys.argv:
        print("AI Git Commit Writer")
        print("Usage: python -m src")
        print("Reads staged git changes and suggests Conventional Commit messages.")
        sys.exit(0)

    diff = get_staged_diff()
    
    if not diff:
        print("❌ No staged changes found.")
        if has_unstaged_changes():
            print("⚠️ You have modified files that are not staged.")
            print("Please run `git add <file>` before using this tool.")
        sys.exit(1)
        
    options = generate_commit_options(diff)
    
    if not options:
        print("❌ AI failed to generate commit messages.")
        sys.exit(1)
        
    print("\n💡 Suggested Commits:")
    for i, opt in enumerate(options, 1):
        print(f"  [{i}] {opt}")
    print("  [r] Regenerate")
    print("  [q] Quit")
    
    while True:
        choice = input("\nSelect an option: ").strip().lower()
        
        if choice == 'q':
            print("Aborted.")
            sys.exit(0)
            
        if choice == 'r':
            options = generate_commit_options(diff)
            print("\n💡 Suggested Commits:")
            for i, opt in enumerate(options, 1):
                print(f"  [{i}] {opt}")
            continue
            
        try:
            idx = int(choice)
            if 1 <= idx <= len(options):
                selected = options[idx - 1]
                print(f"\nSelected: {selected}")
                success = commit_changes(selected)
                if success:
                    print("✅ Successfully committed.")
                else:
                    print("❌ Commit failed.")
                break
            else:
                print("Invalid number.")
        except ValueError:
            print("Please enter a valid option.")

if __name__ == "__main__":
    main()

# Product Requirements Document (PRD)

**Project Title:** Day 007 - AI Git Commit Writer
**Category:** Python - AI-Assisted OS & File Automation
**Target Audience:** Software Engineers, DevOps.

## 1. Executive Summary & Objective
The "AI Git Commit Writer" eliminates the problem of vague, unhelpful commit messages (like "fixed bug" or "update"). By hooking into `git diff`, it extracts the actual code changes, sends them to the OpenAI API (via `AI_Core_Utilities`), and generates a descriptive, conventional-commit-formatted message (e.g., `fix(auth): resolve null pointer in token validation`).

## 2. Core Features & Capabilities
- **Diff Parsing:** Automatically runs `git diff --staged` to grab currently staged changes.
- **Conventional Commits:** Forces the LLM to adhere to the Conventional Commits specification (`feat:`, `fix:`, `chore:`, etc.).
- **Interactive Mode:** Presents 3 options to the user in the CLI. The user can select one, or ask the AI to regenerate.
- **Direct Commit:** Optionally executes the `git commit -m` command automatically upon user selection.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Subprocess functional scripting (heavy reliance on the `subprocess` module).
- **Argument Parsing:** `sys.argv`.
- **Dependencies:** `python-dotenv`, `openai`, `subprocess`.

### 3.1 Required Directory Structure
```text
Day_007_AI_Git_Commit_Writer/
├── Day_007_AI_Git_Commit_Writer_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── git_utils.py
│   └── commit_writer.py
└── tests/
    ├── __init__.py
    └── test_git_utils.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Open Source Contributor" style. Heavily features badges and installation instructions for global CLI usage.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `init: scaffold commit writer project`.
  - **Commit 2:** Message: `feat: add subprocess wrapper for git diff`.
  - **Commit 3:** Message: `feat: integrate OpenAI for message generation`.

## 5. Security & Edge Cases
- **Staged vs Unstaged:** Ensure it gracefully handles cases where the user has modified files but hasn't run `git add` yet (prompt the user to stage files first).
- **Token Limits:** A massive refactor diff might exceed token limits. The tool must chunk or truncate the diff, prioritizing filenames and function signatures.

import sys
import subprocess
from pathlib import Path
from unittest.mock import patch, MagicMock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from git_utils import get_staged_diff, has_unstaged_changes, commit_changes

@patch("subprocess.run")
def test_get_staged_diff(mock_run):
    mock_run.return_value = MagicMock(stdout="diff content")
    assert get_staged_diff() == "diff content"
    mock_run.assert_called_with(["git", "diff", "--staged"], capture_output=True, text=True, check=True)

@patch("subprocess.run")
def test_has_unstaged_changes_true(mock_run):
    # Output of git status --porcelain
    mock_run.return_value = MagicMock(stdout=" M file.txt\n")
    assert has_unstaged_changes() is True

@patch("subprocess.run")
def test_has_unstaged_changes_false(mock_run):
    mock_run.return_value = MagicMock(stdout="M  file.txt\n") # Fully staged
    assert has_unstaged_changes() is False

@patch("subprocess.run")
def test_commit_changes(mock_run):
    mock_run.return_value = MagicMock()
    assert commit_changes("feat: testing") is True
    mock_run.assert_called_with(["git", "commit", "-m", "feat: testing"], check=True)

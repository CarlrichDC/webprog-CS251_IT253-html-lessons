from pathlib import Path
import subprocess

REPO_ROOT = Path(__file__).resolve().parent

subprocess.run(["git", "checkout", "main"], cwd=REPO_ROOT, check=True)
subprocess.run(["git", "add", "."], cwd=REPO_ROOT, check=True)
subprocess.run(
    ["git", "commit", "-m", "Wk04 Day 02 Task 01: Save script before creating feature/rwd from main"],
    cwd=REPO_ROOT,
    check=False,
)
subprocess.run(["git", "push", "origin", "main"], cwd=REPO_ROOT, check=False)

subprocess.run(["git", "checkout", "-B", "feature/rwd", "main"], cwd=REPO_ROOT, check=True)
subprocess.run(["git", "push", "--force-with-lease", "-u", "origin", "feature/rwd"], cwd=REPO_ROOT, check=True)
print("Created/updated feature/rwd from main and pushed to origin/feature/rwd.")

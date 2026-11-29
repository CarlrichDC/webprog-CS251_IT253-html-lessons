from pathlib import Path
import subprocess

REPO_ROOT = Path(__file__).resolve().parent

subprocess.run(["git", "checkout", "main"], cwd=REPO_ROOT, check=True)
subprocess.run(["git", "add", "."], cwd=REPO_ROOT, check=True)
subprocess.run(
    ["git", "commit", "-m", "Save task script before syncing feature/css-grid from main"],
    cwd=REPO_ROOT,
    check=False,
)
subprocess.run(["git", "push", "origin", "main"], cwd=REPO_ROOT, check=False)

subprocess.run(["git", "checkout", "-B", "feature/css-grid", "main"], cwd=REPO_ROOT, check=True)
subprocess.run(["git", "push", "--force-with-lease", "-u", "origin", "feature/css-grid"], cwd=REPO_ROOT, check=True)
print("Reset feature/css-grid from main and pushed to origin/feature/css-grid.")

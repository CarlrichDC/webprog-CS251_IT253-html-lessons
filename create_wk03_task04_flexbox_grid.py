from pathlib import Path
import subprocess

REPO_ROOT = Path(__file__).resolve().parent

subprocess.run(["git", "checkout", "feature/css-grid"], cwd=REPO_ROOT, check=True)
subprocess.run(["git", "add", "."], cwd=REPO_ROOT, check=True)
subprocess.run(
    ["git", "commit", "-m", "Save script before branching feature/css-flexbox-grid from feature/css-grid"],
    cwd=REPO_ROOT,
    check=False,
)
subprocess.run(["git", "push", "origin", "feature/css-grid"], cwd=REPO_ROOT, check=False)

subprocess.run(["git", "checkout", "-B", "feature/css-flexbox-grid", "feature/css-grid"], cwd=REPO_ROOT, check=True)
subprocess.run(["git", "push", "--force-with-lease", "-u", "origin", "feature/css-flexbox-grid"], cwd=REPO_ROOT, check=True)
print("Created/updated feature/css-flexbox-grid from feature/css-grid and pushed to origin.")

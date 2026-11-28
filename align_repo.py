from pathlib import Path
import argparse
import shutil
import subprocess

REPO_ROOT = Path(__file__).resolve().parent
HOME_DIR = REPO_ROOT / "home"
INTRO_DIR = REPO_ROOT / "introduction"

GALLERY_IMAGES = ["gym.jpg", "setup.jpg", "immo_3.png", "stream.jpg"]
STRAY_ROOT_FILES = ["introduction .html", "introduction.html", "yuhwad.jpg", "pip.jpg", *GALLERY_IMAGES]


def run_git(args: list[str], check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=REPO_ROOT, check=check)


def ensure_branch_from(branch: str, base: str) -> None:
    exists = run_git(["show-ref", "--verify", "--quiet", f"refs/heads/{branch}"], check=False).returncode == 0
    if exists:
        run_git(["checkout", branch])
        run_git(["reset", "--hard", base])
    else:
        run_git(["checkout", "-b", branch, base])


def main() -> None:
    parser = argparse.ArgumentParser(description="Align repo structure to reference while keeping Bento Grid page.")
    parser.add_argument("--push", action="store_true", help="Push main, backup, and feature branches to origin")
    args = parser.parse_args()

    run_git(["fetch", "origin"], check=False)
    run_git(["checkout", "main"])

    ensure_branch_from("bento-grid-backup", "main")
    run_git(["checkout", "main"])

    HOME_DIR.mkdir(parents=True, exist_ok=True)
    INTRO_DIR.mkdir(parents=True, exist_ok=True)

    home_index = HOME_DIR / "index.html"
    if not home_index.exists():
        home_index.write_text(
            """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Home - WEBPROG</title>
</head>
<body>
  <h1>My First WEBPROG Heading</h1>
  <p>My first paragraph.</p>
  <p><a href="../introduction/index.html">Go to Personal Profile</a></p>
</body>
</html>
""",
            encoding="utf-8",
        )

    for img in GALLERY_IMAGES:
        src = REPO_ROOT / img
        dst = INTRO_DIR / img
        if src.exists() and not dst.exists():
            shutil.copy2(src, dst)

    intro_index = INTRO_DIR / "index.html"
    root_index = REPO_ROOT / "index.html"
    if not intro_index.exists() and root_index.exists():
        shutil.copy2(root_index, intro_index)

    for fname in STRAY_ROOT_FILES:
        target = REPO_ROOT / fname
        if target.exists() and target.is_file():
            target.unlink()

    readme = REPO_ROOT / "README.md"
    if not readme.exists():
        readme.write_text("# webprog-CS251_IT253-html-lessons\n", encoding="utf-8")

    run_git(["add", "-A"])
    run_git(["commit", "-m", "Organize main into home/, introduction/, and README.md"], check=False)

    for branch in ["feature/css", "feature/css-flexbox", "feature/css-grid", "feature/rwd", "feature/bootstrap5"]:
        ensure_branch_from(branch, "main")

    ensure_branch_from("feature/css-flexbox-grid", "feature/css-grid")
    run_git(["checkout", "main"])

    if args.push:
        all_branches = [
            "main",
            "bento-grid-backup",
            "feature/css",
            "feature/css-flexbox",
            "feature/css-grid",
            "feature/css-flexbox-grid",
            "feature/rwd",
            "feature/bootstrap5",
        ]
        for b in all_branches:
            run_git(["push", "-u", "origin", b], check=False)
        print("Pushed aligned branches to origin.")
    else:
        print("Aligned locally on main and created task branches. Run with --push to push to origin.")


if __name__ == "__main__":
    main()

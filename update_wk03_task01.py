from pathlib import Path
import subprocess

REPO_ROOT = Path(__file__).resolve().parent
INTRO_DIR = REPO_ROOT / "introduction"
CSS_DIR = INTRO_DIR / "css"
CSS_DIR.mkdir(parents=True, exist_ok=True)

mystyle_css = """/* Custom CSS stylesheet for Wk03 Day 01 Task 01 */
body {
  background-color: #12091f;
  color: #f5ecff;
  font-family: "Segoe UI", Arial, sans-serif;
  line-height: 1.65;
  margin: 0;
  padding: 28px 18px;
}

.page-wrapper {
  max-width: 900px;
  margin: 0 auto;
}

#top-header {
  background-color: #1f1035;
  border: 1px solid #5a2d82;
  border-left: 6px solid #e11d48;
  border-radius: 12px;
  padding: 22px 26px;
  margin-bottom: 20px;
}

h1, #main-heading {
  margin: 0 0 12px 0;
  font-size: 1.6rem;
  color: #ffffff;
  letter-spacing: 0.3px;
}

h2 {
  margin-top: 0;
  font-size: 1.22rem;
  color: #fb7185;
  border-bottom: 1px solid #472269;
  padding-bottom: 6px;
}

.nav-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 14px;
}

.nav-bar a {
  color: #f472b6;
  text-decoration: none;
  font-weight: 600;
}

.nav-bar a:hover {
  color: #ffffff;
  text-decoration: underline;
}

.content-card {
  background-color: #190e2b;
  border: 1px solid #472269;
  border-radius: 12px;
  padding: 20px 26px;
  margin-bottom: 18px;
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.35);
}

.accent-text {
  color: #fb7185;
  font-weight: 700;
}

.inline-tag {
  color: #f472b6;
  font-weight: 700;
}

a {
  color: #c084fc;
}

a:hover {
  color: #f0abfc;
}

table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 10px;
}

th, td {
  border: 1px solid #472269;
  padding: 10px 14px;
  text-align: left;
}

th {
  background-color: #2b1447;
  color: #fda4af;
}

tr.edu-row:hover td {
  background-color: #24113c;
}

ul, ol {
  padding-left: 22px;
  margin-bottom: 0;
}

li {
  margin-bottom: 7px;
}

.gallery-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16px;
  margin-top: 12px;
}

.gallery-card {
  background-color: #22133a;
  border: 1px solid #5a2d82;
  border-radius: 10px;
  padding: 12px;
}

.gallery-img {
  width: 100%;
  height: 230px;
  object-fit: cover;
  border: 1px solid #e11d48;
  border-radius: 8px;
  display: block;
}

.gallery-caption {
  margin: 9px 0 0 0;
  font-size: 0.9rem;
  color: #e9d5ff;
}
"""

(CSS_DIR / "mystyle.css").write_text(mystyle_css, encoding="utf-8")

intro_html = INTRO_DIR / "index.html"
if intro_html.exists():
    content = intro_html.read_text(encoding="utf-8")
    link_tag = '  <link rel="stylesheet" href="css/mystyle.css">'
    if 'href="css/mystyle.css"' not in content:
        if "</head>" in content:
            content = content.replace("</head>", f"{link_tag}\n</head>", 1)
        else:
            content = f"{link_tag}\n{content}"
        intro_html.write_text(content, encoding="utf-8")

subprocess.run(["git", "checkout", "feature/css"], cwd=REPO_ROOT, check=True)
subprocess.run(["git", "merge", "--no-edit", "main"], cwd=REPO_ROOT, check=False)
subprocess.run(["git", "add", "."], cwd=REPO_ROOT, check=True)
subprocess.run(
    ["git", "commit", "-m", "Wk03 Day 01 Task 01: Add custom styles to introduction/css/mystyle.css"],
    cwd=REPO_ROOT,
    check=False,
)
subprocess.run(["git", "push", "-u", "origin", "feature/css"], cwd=REPO_ROOT, check=True)
print("Updated introduction/css/mystyle.css on feature/css and pushed to origin/feature/css.")

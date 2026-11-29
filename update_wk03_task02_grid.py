from pathlib import Path
import subprocess

REPO_ROOT = Path(__file__).resolve().parent
INTRO_DIR = REPO_ROOT / "introduction"
CSS_DIR = INTRO_DIR / "css"
INTRO_DIR.mkdir(parents=True, exist_ok=True)
CSS_DIR.mkdir(parents=True, exist_ok=True)

grid_css = """/* Wk03 Day 02 Task 02 - CSS Grid layout */
* {
  box-sizing: border-box;
}

body {
  margin: 0;
  padding: 24px 16px;
  font-family: Arial, sans-serif;
  line-height: 1.6;
  background-color: #12091f;
  color: #f5ecff;
}

.grid-page {
  max-width: 1020px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: repeat(12, 1fr);
  grid-template-areas:
    "header header header header header header header header header header header header"
    "about about about about about about goals goals goals goals goals goals"
    "edu edu edu edu exp exp exp exp hob hob hob hob"
    "gallery gallery gallery gallery gallery gallery gallery gallery gallery gallery gallery gallery";
  gap: 18px;
}

.grid-header {
  grid-area: header;
  background-color: #1e1035;
  border: 1px solid #5a2d82;
  border-left: 6px solid #e11d48;
  border-radius: 10px;
  padding: 20px 24px;
  display: grid;
  gap: 12px;
}

.header-bar {
  display: grid;
  grid-template-columns: 1fr auto;
  align-items: center;
  gap: 12px;
}

h1 {
  margin: 0;
  font-size: 1.5rem;
  color: #ffffff;
}

.grid-badge {
  background-color: #3b1434;
  border: 1px solid #e11d48;
  color: #fda4af;
  padding: 4px 12px;
  border-radius: 999px;
  font-size: 0.8rem;
  font-weight: bold;
}

.grid-nav {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
  gap: 10px;
}

.grid-nav a {
  color: #f472b6;
  text-decoration: none;
  background-color: #2a1548;
  border: 1px solid #6b369c;
  padding: 7px 12px;
  border-radius: 6px;
  font-weight: bold;
  font-size: 0.9rem;
  text-align: center;
}

.grid-nav a:hover {
  background-color: #3b1e63;
  color: #ffffff;
}

.grid-card {
  background-color: #190e2b;
  border: 1px solid #472269;
  border-radius: 10px;
  padding: 18px 22px;
}

#about {
  grid-area: about;
}

#goals {
  grid-area: goals;
}

#education {
  grid-area: edu;
}

#experience {
  grid-area: exp;
}

#hobbies {
  grid-area: hob;
}

#gallery {
  grid-area: gallery;
  display: grid;
  gap: 14px;
}

h2 {
  margin: 0 0 8px 0;
  font-size: 1.18rem;
  color: #fb7185;
}

ul {
  margin: 0;
  padding-left: 20px;
}

li {
  margin-bottom: 6px;
}

.gallery-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
  gap: 14px;
}

.gallery-card {
  background-color: #22133a;
  border: 1px solid #5a2d82;
  border-radius: 8px;
  padding: 10px;
  display: grid;
  grid-template-rows: 190px auto;
  gap: 8px;
}

.gallery-photo {
  width: 100%;
  height: 190px;
  object-fit: cover;
  border-radius: 6px;
  border: 1px solid #e11d48;
  display: block;
}

.gallery-caption {
  margin: 0;
  font-size: 0.88rem;
  color: #e9d5ff;
  word-break: break-word;
}

@media (max-width: 780px) {
  .grid-page {
    grid-template-columns: 1fr;
    grid-template-areas:
      "header"
      "about"
      "goals"
      "edu"
      "exp"
      "hob"
      "gallery";
  }

  .header-bar {
    grid-template-columns: 1fr;
    justify-items: start;
  }
}
"""

(CSS_DIR / "grid.css").write_text(grid_css, encoding="utf-8")

images = [
    ("gym.jpg", "Carlrich Lauren Nipas Dela Cruz gym mirror photo"),
    ("setup.jpg", "Dual-monitor streaming and gaming desk setup"),
    ("immo_3.png", "Valorant Immortal 3 rank screen"),
    ("stream.jpg", "Livestream overlay and gameplay view"),
]

gallery_cards = []
for fname, alt in images:
    if (INTRO_DIR / fname).exists():
        gallery_cards.append(
            f'        <div class="gallery-card">\n'
            f'          <img src="{fname}" alt="{alt}" class="gallery-photo">\n'
            f'          <p class="gallery-caption">{fname}</p>\n'
            f'        </div>'
        )
    else:
        gallery_cards.append(
            f'        <div class="gallery-card">\n'
            f'          <p class="gallery-caption">{alt} ({fname})</p>\n'
            f'        </div>'
        )

gallery_html = "\n".join(gallery_cards)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Personal Profile Web Page of Carlrich Lauren Nipas Dela Cruz</title>
  <link rel="stylesheet" href="css/grid.css">
</head>
<body>
  <div class="grid-page">
    <header class="grid-header">
      <div class="header-bar">
        <h1>Personal Profile Web Page of Carlrich Lauren Nipas Dela Cruz</h1>
        <span class="grid-badge">CSS Grid Layout</span>
      </div>
      <nav class="grid-nav" aria-label="Profile sections">
        <a href="#about">About Me</a>
        <a href="#goals">Goals</a>
        <a href="#education">Education</a>
        <a href="#experience">IT Experience</a>
        <a href="#hobbies">Hobbies</a>
        <a href="#gallery">Picture Gallery</a>
      </nav>
    </header>

    <section class="grid-card" id="about">
      <h2>About Me</h2>
      <p>3rd-year BSCS-SF student at Asia Pacific College in Para&ntilde;aque City, focusing on cybersecurity, software development, fitness, and content creation.</p>
    </section>

    <section class="grid-card" id="goals">
      <h2>Goals In Life / Dream</h2>
      <p>Grow as a computer science and cybersecurity professional, build impactful software and creative projects, and stay consistent in fitness and tech.</p>
    </section>

    <section class="grid-card" id="education">
      <h2>Education</h2>
      <ul>
        <li>BS Computer Science specializing in Cybersecurity and Forensics (BSCS-SF) &ndash; Asia Pacific College</li>
        <li>Senior High School Graduate &ndash; Universal College of Para&ntilde;aque</li>
      </ul>
    </section>

    <section class="grid-card" id="experience">
      <h2>IT Experience</h2>
      <ul>
        <li>Jester&apos;s Hat &ndash; Python &amp; Tkinter AES file encryption project</li>
        <li>MODESIM &ndash; Python agent-based social network misinformation simulation</li>
        <li>Security labs and web/database projects using Kali Linux, Greenbone, MySQL, React, and Vite</li>
      </ul>
    </section>

    <section class="grid-card" id="hobbies">
      <h2>Hobbies</h2>
      <ul>
        <li>Weightlifting, powerlifting, and Push-Pull-Legs (PPL) gym training</li>
        <li>Competitive Valorant, Minecraft Java Edition, and TikTok Live streaming (@freakurr)</li>
        <li>Video editing, PC hardware, and Pok&eacute;mon</li>
      </ul>
    </section>

    <section class="grid-card" id="gallery">
      <h2>Picture Gallery</h2>
      <div class="gallery-grid">
{gallery_html}
      </div>
    </section>
  </div>
</body>
</html>
"""

subprocess.run(["git", "checkout", "feature/css-grid"], cwd=REPO_ROOT, check=True)
(INTRO_DIR / "index.html").write_text(html, encoding="utf-8")
subprocess.run(["git", "add", "."], cwd=REPO_ROOT, check=True)
subprocess.run(
    ["git", "commit", "-m", "Wk03 Day 02 Task 02: Update personal profile web page to use css-grid"],
    cwd=REPO_ROOT,
    check=False,
)
subprocess.run(["git", "push", "-u", "origin", "feature/css-grid"], cwd=REPO_ROOT, check=True)
print("Updated introduction/index.html with CSS Grid on feature/css-grid and pushed.")

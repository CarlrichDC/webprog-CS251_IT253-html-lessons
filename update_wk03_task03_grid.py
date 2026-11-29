from pathlib import Path
import subprocess

REPO_ROOT = Path(__file__).resolve().parent
INTRO_DIR = REPO_ROOT / "introduction"
CSS_DIR = INTRO_DIR / "css"
INTRO_DIR.mkdir(parents=True, exist_ok=True)
CSS_DIR.mkdir(parents=True, exist_ok=True)

grid_css = """/* Wk03 Day 02 Task 03 - Full CSS Grid integration */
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

.grid-shell {
  max-width: 1040px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: repeat(6, minmax(0, 1fr));
  grid-auto-rows: minmax(120px, auto);
  gap: 18px;
}

.grid-banner {
  grid-column: 1 / -1;
  background-color: #1e1035;
  border: 1px solid #5a2d82;
  border-left: 6px solid #e11d48;
  border-radius: 10px;
  padding: 20px 24px;
  display: grid;
  gap: 12px;
}

.banner-head {
  display: grid;
  grid-template-columns: 1fr auto;
  align-items: center;
  justify-items: stretch;
  gap: 12px;
}

h1 {
  margin: 0;
  font-size: 1.5rem;
  color: #ffffff;
}

.tag-pill {
  justify-self: end;
  align-self: center;
  background-color: #3b1434;
  border: 1px solid #e11d48;
  color: #fda4af;
  padding: 4px 12px;
  border-radius: 999px;
  font-size: 0.8rem;
  font-weight: bold;
}

.quick-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(125px, 1fr));
  gap: 10px;
}

.quick-grid a {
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

.quick-grid a:hover {
  background-color: #3b1e63;
  color: #ffffff;
}

.grid-box {
  background-color: #190e2b;
  border: 1px solid #472269;
  border-radius: 10px;
  padding: 18px 22px;
  display: grid;
  align-content: start;
  gap: 8px;
}

.span-3 {
  grid-column: span 3;
}

.span-2 {
  grid-column: span 2;
}

.span-all {
  grid-column: 1 / -1;
}

h2 {
  margin: 0;
  font-size: 1.18rem;
  color: #fb7185;
}

p {
  margin: 0;
}

ul {
  margin: 0;
  padding-left: 20px;
}

li {
  margin-bottom: 6px;
}

.photo-matrix {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(215px, 1fr));
  grid-auto-flow: dense;
  gap: 14px;
}

.photo-tile {
  background-color: #22133a;
  border: 1px solid #5a2d82;
  border-radius: 8px;
  padding: 10px;
  display: grid;
  grid-template-rows: 195px auto;
  align-items: stretch;
  gap: 8px;
}

.photo-thumb {
  width: 100%;
  height: 195px;
  object-fit: cover;
  border-radius: 6px;
  border: 1px solid #e11d48;
  display: block;
}

.photo-label {
  margin: 0;
  font-size: 0.88rem;
  color: #e9d5ff;
  word-break: break-word;
}

@media (max-width: 820px) {
  .grid-shell {
    grid-template-columns: 1fr;
  }

  .span-3,
  .span-2,
  .span-all {
    grid-column: 1 / -1;
  }

  .banner-head {
    grid-template-columns: 1fr;
  }

  .tag-pill {
    justify-self: start;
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

photo_tiles = []
for fname, alt in images:
    if (INTRO_DIR / fname).exists():
        photo_tiles.append(
            f'        <div class="photo-tile">\n'
            f'          <img src="{fname}" alt="{alt}" class="photo-thumb">\n'
            f'          <p class="photo-label">{fname}</p>\n'
            f'        </div>'
        )
    else:
        photo_tiles.append(
            f'        <div class="photo-tile">\n'
            f'          <p class="photo-label">{alt} ({fname})</p>\n'
            f'        </div>'
        )

photo_matrix_html = "\n".join(photo_tiles)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Personal Profile Web Page of Carlrich Lauren Nipas Dela Cruz</title>
  <link rel="stylesheet" href="css/grid.css">
</head>
<body>
  <div class="grid-shell">
    <header class="grid-banner">
      <div class="banner-head">
        <h1>Personal Profile Web Page of Carlrich Lauren Nipas Dela Cruz</h1>
        <span class="tag-pill">CSS Grid Integrated</span>
      </div>
      <nav class="quick-grid" aria-label="Profile sections">
        <a href="#about">About Me</a>
        <a href="#goals">Goals</a>
        <a href="#education">Education</a>
        <a href="#experience">IT Experience</a>
        <a href="#hobbies">Hobbies</a>
        <a href="#gallery">Picture Gallery</a>
      </nav>
    </header>

    <section class="grid-box span-3" id="about">
      <h2>About Me</h2>
      <p>3rd-year BSCS-SF student at Asia Pacific College in Para&ntilde;aque City, focusing on cybersecurity, software development, fitness, and content creation.</p>
    </section>

    <section class="grid-box span-3" id="goals">
      <h2>Goals In Life / Dream</h2>
      <p>Grow as a computer science and cybersecurity professional, build impactful software and creative projects, and stay consistent in fitness and tech.</p>
    </section>

    <section class="grid-box span-2" id="education">
      <h2>Education</h2>
      <ul>
        <li>BS Computer Science specializing in Cybersecurity and Forensics (BSCS-SF) &ndash; Asia Pacific College</li>
        <li>Senior High School Graduate &ndash; Universal College of Para&ntilde;aque</li>
      </ul>
    </section>

    <section class="grid-box span-2" id="experience">
      <h2>IT Experience</h2>
      <ul>
        <li>Jester&apos;s Hat &ndash; Python &amp; Tkinter AES file encryption project</li>
        <li>MODESIM &ndash; Python agent-based social network misinformation simulation</li>
        <li>Security labs and web/database projects using Kali Linux, Greenbone, MySQL, React, and Vite</li>
      </ul>
    </section>

    <section class="grid-box span-2" id="hobbies">
      <h2>Hobbies</h2>
      <ul>
        <li>Weightlifting, powerlifting, and Push-Pull-Legs (PPL) gym training</li>
        <li>Competitive Valorant, Minecraft Java Edition, and TikTok Live streaming (@freakurr)</li>
        <li>Video editing, PC hardware, and Pok&eacute;mon</li>
      </ul>
    </section>

    <section class="grid-box span-all" id="gallery">
      <h2>Picture Gallery</h2>
      <div class="photo-matrix">
{photo_matrix_html}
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
    ["git", "commit", "-m", "Wk03 Day 02 Task 03: Integrate css-grid into personal profile web page"],
    cwd=REPO_ROOT,
    check=False,
)
subprocess.run(["git", "push", "-u", "origin", "feature/css-grid"], cwd=REPO_ROOT, check=True)
print("Integrated CSS Grid into personal profile web page on feature/css-grid and pushed.")

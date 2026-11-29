from pathlib import Path
import subprocess

REPO_ROOT = Path(__file__).resolve().parent
INTRO_DIR = REPO_ROOT / "introduction"
CSS_DIR = INTRO_DIR / "css"
INTRO_DIR.mkdir(parents=True, exist_ok=True)
CSS_DIR.mkdir(parents=True, exist_ok=True)

flexbox_css = """/* Wk03 Day 01 Task 05 - Flexbox layout features */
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

.flex-app {
  max-width: 1000px;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 18px;
}

.flex-header {
  background-color: #1e1035;
  border: 1px solid #5a2d82;
  border-left: 6px solid #e11d48;
  border-radius: 10px;
  padding: 20px 24px;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.header-top {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
}

h1 {
  margin: 0;
  font-size: 1.5rem;
  color: #ffffff;
  flex: 1 1 420px;
}

.badge-pill {
  background-color: #3b1434;
  border: 1px solid #e11d48;
  color: #fda4af;
  padding: 4px 10px;
  border-radius: 999px;
  font-size: 0.8rem;
  font-weight: bold;
  align-self: flex-start;
}

.flex-nav {
  display: flex;
  flex-wrap: wrap;
  justify-content: flex-start;
  align-items: center;
  gap: 10px;
}

.flex-nav a {
  color: #f472b6;
  text-decoration: none;
  background-color: #2a1548;
  border: 1px solid #6b369c;
  padding: 6px 12px;
  border-radius: 6px;
  font-weight: bold;
  font-size: 0.9rem;
}

.flex-nav a:hover {
  background-color: #3b1e63;
  color: #ffffff;
}

.flex-band {
  display: flex;
  flex-wrap: wrap;
  align-items: stretch;
  align-content: flex-start;
  gap: 18px;
}

.flex-panel {
  flex: 1 1 280px;
  min-width: 0;
  background-color: #190e2b;
  border: 1px solid #472269;
  border-radius: 10px;
  padding: 18px 22px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.panel-featured {
  flex-grow: 1.35;
}

.panel-order-early {
  order: -1;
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

.gallery-section {
  background-color: #190e2b;
  border: 1px solid #472269;
  border-radius: 10px;
  padding: 18px 22px;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.gallery-strip {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: stretch;
  align-content: space-evenly;
  gap: 14px;
}

.gallery-tile {
  flex: 1 1 210px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  background-color: #22133a;
  border: 1px solid #5a2d82;
  border-radius: 8px;
  padding: 10px;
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
  margin: 8px 0 0 0;
  font-size: 0.88rem;
  color: #e9d5ff;
  word-break: break-word;
}
"""

(CSS_DIR / "flexbox.css").write_text(flexbox_css, encoding="utf-8")

images = [
    ("gym.jpg", "Carlrich Lauren Nipas Dela Cruz gym mirror photo"),
    ("setup.jpg", "Dual-monitor streaming and gaming desk setup"),
    ("immo_3.png", "Valorant Immortal 3 rank screen"),
    ("stream.jpg", "Livestream overlay and gameplay view"),
]

gallery_tiles = []
for fname, alt in images:
    if (INTRO_DIR / fname).exists():
        gallery_tiles.append(
            f'        <div class="gallery-tile">\n'
            f'          <img src="{fname}" alt="{alt}" class="gallery-photo">\n'
            f'          <p class="gallery-caption">{fname}</p>\n'
            f'        </div>'
        )
    else:
        gallery_tiles.append(
            f'        <div class="gallery-tile">\n'
            f'          <p class="gallery-caption">{alt} ({fname})</p>\n'
            f'        </div>'
        )

gallery_html = "\n".join(gallery_tiles)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Personal Profile Web Page of Carlrich Lauren Nipas Dela Cruz</title>
  <link rel="stylesheet" href="css/flexbox.css">
</head>
<body>
  <div class="flex-app">
    <header class="flex-header">
      <div class="header-top">
        <h1>Personal Profile Web Page of Carlrich Lauren Nipas Dela Cruz</h1>
        <span class="badge-pill">Flexbox Layout</span>
      </div>
      <nav class="flex-nav" aria-label="Profile sections">
        <a href="#about">About Me</a>
        <a href="#goals">Goals</a>
        <a href="#education">Education</a>
        <a href="#experience">IT Experience</a>
        <a href="#hobbies">Hobbies</a>
        <a href="#gallery">Picture Gallery</a>
      </nav>
    </header>

    <section class="flex-band">
      <article class="flex-panel panel-featured panel-order-early" id="about">
        <div>
          <h2>About Me</h2>
          <p>3rd-year BSCS-SF student at Asia Pacific College in Para&ntilde;aque City, focusing on cybersecurity, software development, fitness, and content creation.</p>
        </div>
      </article>

      <article class="flex-panel" id="goals">
        <div>
          <h2>Goals In Life / Dream</h2>
          <p>Grow as a computer science and cybersecurity professional, build impactful software and creative projects, and stay consistent in fitness and tech.</p>
        </div>
      </article>
    </section>

    <section class="flex-band">
      <article class="flex-panel" id="education">
        <div>
          <h2>Education</h2>
          <ul>
            <li>BS Computer Science specializing in Cybersecurity and Forensics (BSCS-SF) &ndash; Asia Pacific College</li>
            <li>Senior High School Graduate &ndash; Universal College of Para&ntilde;aque</li>
          </ul>
        </div>
      </article>

      <article class="flex-panel panel-featured" id="experience">
        <div>
          <h2>IT Experience</h2>
          <ul>
            <li>Jester&apos;s Hat &ndash; Python &amp; Tkinter AES file encryption project</li>
            <li>MODESIM &ndash; Python agent-based social network misinformation simulation</li>
            <li>Security labs and web/database projects using Kali Linux, Greenbone, MySQL, React, and Vite</li>
          </ul>
        </div>
      </article>

      <article class="flex-panel" id="hobbies">
        <div>
          <h2>Hobbies</h2>
          <ul>
            <li>Weightlifting, powerlifting, and Push-Pull-Legs (PPL) gym training</li>
            <li>Competitive Valorant, Minecraft Java Edition, and TikTok Live streaming (@freakurr)</li>
            <li>Video editing, PC hardware, and Pok&eacute;mon</li>
          </ul>
        </div>
      </article>
    </section>

    <section class="gallery-section" id="gallery">
      <h2>Picture Gallery</h2>
      <div class="gallery-strip">
{gallery_html}
      </div>
    </section>
  </div>
</body>
</html>
"""

subprocess.run(["git", "checkout", "feature/css-flexbox"], cwd=REPO_ROOT, check=True)
(INTRO_DIR / "index.html").write_text(html, encoding="utf-8")
subprocess.run(["git", "add", "."], cwd=REPO_ROOT, check=True)
subprocess.run(
    ["git", "commit", "-m", "Wk03 Day 01 Task 05: Integrate full flexbox features into personal profile website"],
    cwd=REPO_ROOT,
    check=False,
)
subprocess.run(["git", "push", "-u", "origin", "feature/css-flexbox"], cwd=REPO_ROOT, check=True)
print("Integrated Flexbox features on feature/css-flexbox and pushed.")

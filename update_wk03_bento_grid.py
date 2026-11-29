from pathlib import Path
import subprocess

REPO_ROOT = Path(__file__).resolve().parent
INTRO_DIR = REPO_ROOT / "introduction"
CSS_DIR = INTRO_DIR / "css"
INTRO_DIR.mkdir(parents=True, exist_ok=True)
CSS_DIR.mkdir(parents=True, exist_ok=True)

grid_css = """/* Bento Grid layout for feature/css-grid */
* {
  box-sizing: border-box;
}

html {
  scroll-behavior: smooth;
}

body {
  margin: 0;
  font-family: Arial, Helvetica, sans-serif;
  line-height: 1.55;
  background-color: #0b0b0e;
  color: #f4f4f6;
}

.bento-topbar {
  border-bottom: 1px solid #1f1f26;
  background-color: #0f0f13;
  padding: 14px 20px;
}

.bento-topbar-inner {
  max-width: 1120px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: auto 1fr;
  align-items: center;
  gap: 20px;
}

.bento-brand {
  font-size: 0.85rem;
  font-weight: 700;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: #ffffff;
}

.bento-nav {
  display: flex;
  flex-wrap: wrap;
  justify-content: flex-end;
  gap: 8px;
}

.bento-nav a {
  color: #a1a1aa;
  text-decoration: none;
  font-size: 0.78rem;
  padding: 5px 10px;
  border-radius: 999px;
  border: 1px solid #23232b;
  background-color: #15151a;
}

.bento-nav a:hover {
  color: #ffffff;
  border-color: #3f3f4d;
}

.bento-board {
  max-width: 1120px;
  margin: 24px auto 36px auto;
  padding: 0 20px;
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  grid-auto-rows: minmax(140px, auto);
  grid-auto-flow: dense;
  gap: 14px;
}

.bento-tile {
  background-color: #141419;
  border: 1px solid #25252e;
  border-radius: 16px;
  padding: 20px;
  display: grid;
  align-content: start;
  gap: 8px;
}

.tile-2x1 {
  grid-column: span 2;
}

.tile-1x2 {
  grid-row: span 2;
  align-content: space-between;
}

.tile-2x2 {
  grid-column: span 2;
  grid-row: span 2;
}

.tile-full {
  grid-column: 1 / -1;
}

.bento-hero {
  display: grid;
  grid-template-columns: 96px 1fr;
  align-items: center;
  gap: 20px;
}

.bento-avatar {
  width: 96px;
  height: 96px;
  border-radius: 20px;
  object-fit: cover;
  border: 1px solid #343440;
  background-color: #1e1e26;
}

.bento-label {
  margin: 0;
  font-size: 0.68rem;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: #9ca3af;
}

.bento-title {
  margin: 2px 0 6px 0;
  font-size: 1.55rem;
  font-weight: 700;
  color: #ffffff;
}

.bento-lead {
  margin: 0;
  font-size: 0.88rem;
  color: #d4d4d8;
}

.bento-heading {
  margin: 0;
  font-size: 1.05rem;
  font-weight: 700;
  color: #ffffff;
}

.bento-text {
  margin: 0;
  font-size: 0.84rem;
  color: #b4b4be;
}

.bento-list {
  margin: 0;
  padding-left: 18px;
  font-size: 0.83rem;
  color: #b4b4be;
}

.bento-list li {
  margin-bottom: 6px;
}

.bento-gallery-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px;
  margin-top: 4px;
}

.bento-photo-cell {
  border-radius: 12px;
  overflow: hidden;
  border: 1px solid #282832;
  background-color: #0e0e12;
  display: grid;
}

.bento-photo-cell--wide {
  grid-column: 1 / -1;
}

.bento-img {
  width: 100%;
  height: 155px;
  object-fit: cover;
  display: block;
}

.bento-photo-cell--wide .bento-img {
  height: 170px;
}

.bento-footer {
  max-width: 1120px;
  margin: 0 auto 30px auto;
  padding: 0 20px;
  display: grid;
  grid-template-columns: 1fr auto;
  align-items: center;
  font-size: 0.75rem;
  color: #71717a;
}

.bento-top-link {
  color: #a1a1aa;
  text-decoration: none;
}

.bento-top-link:hover {
  color: #ffffff;
}

@media (max-width: 900px) {
  .bento-board {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .tile-1x2 {
    grid-row: span 1;
  }

  .bento-topbar-inner {
    grid-template-columns: 1fr;
    justify-items: start;
  }

  .bento-nav {
    justify-content: flex-start;
  }
}

@media (max-width: 580px) {
  .bento-board {
    grid-template-columns: 1fr;
  }

  .tile-2x1,
  .tile-2x2,
  .tile-full {
    grid-column: 1 / -1;
  }

  .tile-1x2,
  .tile-2x2 {
    grid-row: span 1;
  }

  .bento-hero {
    grid-template-columns: 1fr;
    text-align: center;
    justify-items: center;
  }

  .bento-gallery-grid {
    grid-template-columns: 1fr;
  }

  .bento-photo-cell--wide {
    grid-column: auto;
  }
}
"""

(CSS_DIR / "grid.css").write_text(grid_css, encoding="utf-8")

avatar_src = "gym.jpg" if (INTRO_DIR / "gym.jpg").exists() else ""
avatar_html = (
    f'<img src="{avatar_src}" alt="Carlrich Lauren Nipas Dela Cruz" class="bento-avatar">'
    if avatar_src
    else '<div class="bento-avatar" aria-hidden="true"></div>'
)

gallery_order = [f for f in ["setup.jpg", "immo_3.png", "stream.jpg"] if (INTRO_DIR / f).exists()]
gallery_items = []
for idx, fname in enumerate(gallery_order):
    wide_cls = " bento-photo-cell--wide" if idx == len(gallery_order) - 1 and len(gallery_order) % 2 == 1 else ""
    gallery_items.append(
        f'          <div class="bento-photo-cell{wide_cls}"><img src="{fname}" alt="{fname}" class="bento-img"></div>'
    )
gallery_html = "\n".join(gallery_items)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Personal Profile Web Page of Carlrich Lauren Nipas Dela Cruz</title>
  <link rel="stylesheet" href="css/grid.css">
</head>
<body id="top">
  <header class="bento-topbar">
    <div class="bento-topbar-inner">
      <div class="bento-brand">Carlrich Lauren Nipas Dela Cruz</div>
      <nav class="bento-nav" aria-label="Bento sections">
        <a href="#about">About</a>
        <a href="#education">Education</a>
        <a href="#experience">Experience</a>
        <a href="#hobbies">Hobbies</a>
        <a href="#goals">Goals</a>
        <a href="#gallery">Gallery</a>
      </nav>
    </div>
  </header>

  <main class="bento-board">
    <section class="bento-tile tile-2x1 bento-hero" id="about">
      {avatar_html}
      <div>
        <p class="bento-label">Bento Profile</p>
        <h1 class="bento-title">Hello, I&apos;m Carlrich.</h1>
        <p class="bento-lead">3rd-year BSCS-SF student at Asia Pacific College in Para&ntilde;aque City, focused on cybersecurity, software development, fitness, and content creation.</p>
      </div>
    </section>

    <section class="bento-tile tile-1x2" id="experience">
      <div>
        <p class="bento-label">01 / Experience</p>
        <h2 class="bento-heading">IT Experience</h2>
      </div>
      <ul class="bento-list">
        <li>Jester&apos;s Hat &ndash; Python &amp; Tkinter AES file encryption project</li>
        <li>MODESIM &ndash; Python agent-based social network misinformation simulation</li>
        <li>Security labs and web/database projects using Kali Linux, Greenbone, MySQL, React, and Vite</li>
      </ul>
    </section>

    <section class="bento-tile" id="education">
      <p class="bento-label">02 / Education</p>
      <h2 class="bento-heading">Education</h2>
      <ul class="bento-list">
        <li>BSCS-SF &ndash; Asia Pacific College</li>
        <li>Senior High School &ndash; Universal College of Para&ntilde;aque</li>
      </ul>
    </section>

    <section class="bento-tile" id="goals">
      <p class="bento-label">03 / Goals</p>
      <h2 class="bento-heading">Goals In Life / Dream</h2>
      <p class="bento-text">Grow as a computer science and cybersecurity professional, build useful projects, and stay consistent in fitness and tech.</p>
    </section>

    <section class="bento-tile tile-2x1" id="hobbies">
      <p class="bento-label">04 / Hobbies</p>
      <h2 class="bento-heading">Hobbies &amp; Interests</h2>
      <ul class="bento-list">
        <li>Weightlifting, powerlifting, and Push-Pull-Legs (PPL) gym training</li>
        <li>Competitive Valorant, Minecraft Java Edition, and TikTok Live streaming (@freakurr)</li>
        <li>Video editing, PC hardware, and Pok&eacute;mon</li>
      </ul>
    </section>

    <section class="bento-tile tile-2x1" id="gallery">
      <p class="bento-label">05 / Bento Gallery</p>
      <h2 class="bento-heading">Picture Gallery</h2>
      <div class="bento-gallery-grid">
{gallery_html}
      </div>
    </section>
  </main>

  <footer class="bento-footer">
    <span>&copy; 2026 Carlrich Lauren Nipas Dela Cruz</span>
    <a href="#top" class="bento-top-link">Back to top &uarr;</a>
  </footer>
</body>
</html>
"""

subprocess.run(["git", "checkout", "feature/css-grid"], cwd=REPO_ROOT, check=True)
(INTRO_DIR / "index.html").write_text(html, encoding="utf-8")
subprocess.run(["git", "add", "."], cwd=REPO_ROOT, check=True)
subprocess.run(
    ["git", "commit", "-m", "Wk03 Day 02: Switch feature/css-grid to bento grid layout"],
    cwd=REPO_ROOT,
    check=False,
)
subprocess.run(["git", "push", "-u", "origin", "feature/css-grid"], cwd=REPO_ROOT, check=True)
print("Updated feature/css-grid to bento grid layout and pushed.")

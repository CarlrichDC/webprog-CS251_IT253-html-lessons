from pathlib import Path
import subprocess

REPO_ROOT = Path(__file__).resolve().parent
INTRO_DIR = REPO_ROOT / "introduction"
CSS_DIR = INTRO_DIR / "css"
INTRO_DIR.mkdir(parents=True, exist_ok=True)
CSS_DIR.mkdir(parents=True, exist_ok=True)

rwd_css = """/* Wk04 Day 02 Task 02 - Responsive Web Design (RWD) CSS */
*,
*::before,
*::after {
  box-sizing: border-box;
}

html {
  scroll-behavior: smooth;
  font-size: 16px;
}

body {
  margin: 0;
  padding: clamp(14px, 3vw, 28px) clamp(12px, 3vw, 24px) 44px;
  font-family: "Segoe UI", Arial, Helvetica, sans-serif;
  line-height: 1.55;
  background-color: #0b0714;
  color: #f5f2ff;
  overflow-x: hidden;
}

.rwd-wrapper {
  width: min(100%, 1080px);
  margin: 0 auto;
  display: grid;
  grid-template-columns: repeat(12, minmax(0, 1fr));
  gap: clamp(12px, 2vw, 18px);
}

.rwd-panel {
  background-color: #161024;
  border: 1px solid #352459;
  border-radius: 14px;
  padding: clamp(16px, 2.5vw, 24px);
}

.rwd-header {
  grid-column: 1 / -1;
  border-left: 5px solid #e11d48;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.rwd-title-row {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
}

.rwd-title {
  margin: 0;
  font-size: clamp(1.25rem, 2.6vw, 1.85rem);
  line-height: 1.2;
  color: #ffffff;
}

.rwd-pill {
  font-size: 0.75rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #fda4af;
  background-color: #2d1029;
  border: 1px solid #be123c;
  padding: 5px 10px;
  border-radius: 999px;
}

.rwd-nav {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.rwd-nav a {
  text-decoration: none;
  color: #f3e8ff;
  background-color: #23183b;
  border: 1px solid #4c337d;
  border-radius: 8px;
  padding: 6px 12px;
  font-size: clamp(0.78rem, 1.2vw, 0.9rem);
  font-weight: 600;
}

.rwd-nav a:hover,
.rwd-nav a:focus-visible {
  background-color: #36235c;
  border-color: #fb7185;
  color: #ffffff;
}

.rwd-about {
  grid-column: span 6;
}

.rwd-goals {
  grid-column: span 6;
}

.rwd-edu {
  grid-column: span 4;
}

.rwd-exp {
  grid-column: span 4;
}

.rwd-hobbies {
  grid-column: span 4;
}

.rwd-gallery-box {
  grid-column: 1 / -1;
}

.rwd-heading {
  margin: 0 0 10px 0;
  font-size: clamp(1.05rem, 1.8vw, 1.3rem);
  color: #fb7185;
}

.rwd-copy,
.rwd-list {
  margin: 0;
  font-size: clamp(0.88rem, 1.2vw, 0.98rem);
  color: #e4dcf7;
}

.rwd-list {
  padding-left: 20px;
}

.rwd-list li {
  margin-bottom: 6px;
}

.rwd-gallery {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
  gap: clamp(12px, 1.8vw, 16px);
  margin-top: 12px;
}

.rwd-photo-card {
  background-color: #1f1633;
  border: 1px solid #432c70;
  border-radius: 10px;
  padding: 10px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.rwd-img {
  max-width: 100%;
  width: 100%;
  height: 190px;
  object-fit: cover;
  border-radius: 8px;
  display: block;
}

.rwd-caption {
  margin: 0;
  font-size: 0.85rem;
  color: #d8c8f8;
  word-break: break-word;
}

.rwd-footer {
  grid-column: 1 / -1;
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
  font-size: 0.82rem;
  color: #b5a6d6;
}

.rwd-footer a {
  color: #fb7185;
  text-decoration: none;
}

/* Tablet breakpoint */
@media (max-width: 900px) {
  .rwd-about,
  .rwd-goals {
    grid-column: 1 / -1;
  }

  .rwd-edu,
  .rwd-exp,
  .rwd-hobbies {
    grid-column: span 6;
  }

  .rwd-hobbies {
    grid-column: 1 / -1;
  }
}

/* Mobile breakpoint */
@media (max-width: 600px) {
  body {
    padding: 12px;
  }

  .rwd-wrapper {
    grid-template-columns: 1fr;
  }

  .rwd-header,
  .rwd-about,
  .rwd-goals,
  .rwd-edu,
  .rwd-exp,
  .rwd-hobbies,
  .rwd-gallery-box,
  .rwd-footer {
    grid-column: 1 / -1;
  }

  .rwd-nav {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .rwd-nav a {
    text-align: center;
  }

  .rwd-img {
    height: auto;
    aspect-ratio: 4 / 3;
  }
}
"""

(CSS_DIR / "rwd.css").write_text(rwd_css, encoding="utf-8")

gallery_items = [
    ("gym.jpg", "Carlrich Lauren Nipas Dela Cruz gym photo"),
    ("setup.jpg", "Streaming and coding desk setup"),
    ("immo_3.png", "Valorant Immortal 3 rank screenshot"),
    ("stream.jpg", "Livestream gameplay view"),
]

cards = []
for fname, alt in gallery_items:
    if (INTRO_DIR / fname).exists():
        cards.append(
            f'        <figure class="rwd-photo-card">\n'
            f'          <img src="{fname}" alt="{alt}" class="rwd-img">\n'
            f'          <figcaption class="rwd-caption">{fname}</figcaption>\n'
            f'        </figure>'
        )
    else:
        cards.append(
            f'        <figure class="rwd-photo-card">\n'
            f'          <figcaption class="rwd-caption">{alt} ({fname})</figcaption>\n'
            f'        </figure>'
        )

gallery_html = "\n".join(cards)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Personal Profile Web Page of Carlrich Lauren Nipas Dela Cruz</title>
  <link rel="stylesheet" href="css/rwd.css">
</head>
<body id="top">
  <div class="rwd-wrapper">
    <header class="rwd-panel rwd-header">
      <div class="rwd-title-row">
        <h1 class="rwd-title">Personal Profile Web Page of Carlrich Lauren Nipas Dela Cruz</h1>
        <span class="rwd-pill">Responsive Web Design</span>
      </div>
      <nav class="rwd-nav" aria-label="Profile navigation">
        <a href="#about">About Me</a>
        <a href="#goals">Goals</a>
        <a href="#education">Education</a>
        <a href="#experience">IT Experience</a>
        <a href="#hobbies">Hobbies</a>
        <a href="#gallery">Picture Gallery</a>
      </nav>
    </header>

    <section class="rwd-panel rwd-about" id="about">
      <h2 class="rwd-heading">About Me</h2>
      <p class="rwd-copy">3rd-year BSCS-SF student at Asia Pacific College in Para&ntilde;aque City, focusing on cybersecurity, software development, fitness, and content creation.</p>
    </section>

    <section class="rwd-panel rwd-goals" id="goals">
      <h2 class="rwd-heading">Goals In Life / Dream</h2>
      <p class="rwd-copy">Grow as a computer science and cybersecurity professional, build impactful software and creative projects, and stay consistent in fitness and tech.</p>
    </section>

    <section class="rwd-panel rwd-edu" id="education">
      <h2 class="rwd-heading">Education</h2>
      <ul class="rwd-list">
        <li>BS Computer Science specializing in Cybersecurity and Forensics (BSCS-SF) &ndash; Asia Pacific College</li>
        <li>Senior High School Graduate &ndash; Universal College of Para&ntilde;aque</li>
      </ul>
    </section>

    <section class="rwd-panel rwd-exp" id="experience">
      <h2 class="rwd-heading">IT Experience</h2>
      <ul class="rwd-list">
        <li>Jester&apos;s Hat &ndash; Python &amp; Tkinter AES file encryption project</li>
        <li>MODESIM &ndash; Python agent-based social network misinformation simulation</li>
        <li>Security labs and web/database projects using Kali Linux, Greenbone, MySQL, React, and Vite</li>
      </ul>
    </section>

    <section class="rwd-panel rwd-hobbies" id="hobbies">
      <h2 class="rwd-heading">Hobbies</h2>
      <ul class="rwd-list">
        <li>Weightlifting, powerlifting, and Push-Pull-Legs (PPL) gym training</li>
        <li>Competitive Valorant, Minecraft Java Edition, and TikTok Live streaming (@freakurr)</li>
        <li>Video editing, PC hardware, and Pok&eacute;mon</li>
      </ul>
    </section>

    <section class="rwd-panel rwd-gallery-box" id="gallery">
      <h2 class="rwd-heading">Picture Gallery</h2>
      <div class="rwd-gallery">
{gallery_html}
      </div>
    </section>

    <footer class="rwd-panel rwd-footer">
      <span>&copy; 2026 Carlrich Lauren Nipas Dela Cruz</span>
      <a href="#top">Back to top &uarr;</a>
    </footer>
  </div>
</body>
</html>
"""

subprocess.run(["git", "checkout", "feature/rwd"], cwd=REPO_ROOT, check=True)
(INTRO_DIR / "index.html").write_text(html, encoding="utf-8")
subprocess.run(["git", "add", "."], cwd=REPO_ROOT, check=True)
subprocess.run(
    ["git", "commit", "-m", "Wk04 Day 02 Task 02: Add responsive web design CSS to personal profile page"],
    cwd=REPO_ROOT,
    check=False,
)
subprocess.run(["git", "push", "-u", "origin", "feature/rwd"], cwd=REPO_ROOT, check=True)
print("Added RWD CSS and updated introduction/index.html on feature/rwd and pushed.")

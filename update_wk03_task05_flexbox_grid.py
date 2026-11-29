from pathlib import Path
import subprocess

REPO_ROOT = Path(__file__).resolve().parent
INTRO_DIR = REPO_ROOT / "introduction"
CSS_DIR = INTRO_DIR / "css"
INTRO_DIR.mkdir(parents=True, exist_ok=True)
CSS_DIR.mkdir(parents=True, exist_ok=True)

combined_css = """/* Combined CSS Grid + Flexbox layout for feature/css-flexbox-grid */
* {
  box-sizing: border-box;
}

html {
  scroll-behavior: smooth;
}

body {
  margin: 0;
  padding: 28px 18px 48px 18px;
  font-family: "Segoe UI", Arial, Helvetica, sans-serif;
  line-height: 1.5;
  background-color: #07050c;
  background-image:
    radial-gradient(circle at 18% 12%, rgba(168, 85, 247, 0.14), transparent 36%),
    radial-gradient(circle at 82% 24%, rgba(225, 29, 72, 0.11), transparent 38%),
    radial-gradient(circle at 55% 75%, rgba(126, 34, 206, 0.14), transparent 42%);
  color: #f4f1fa;
}

/* Outer bento layout powered by CSS Grid */
.bento-wrap {
  max-width: 1120px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  grid-auto-rows: minmax(120px, auto);
  gap: 16px;
}

.bento-box {
  background: linear-gradient(160deg, rgba(24, 17, 36, 0.96) 0%, rgba(13, 10, 20, 0.98) 100%);
  border: 1px solid rgba(168, 85, 247, 0.22);
  border-radius: 16px;
  padding: 22px;
  box-shadow: 0 12px 30px rgba(0, 0, 0, 0.45);
}

/* Inner card flows powered by CSS Flexbox */
.hero-bento {
  grid-column: 1 / 2;
  grid-row: 1 / 3;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 16px;
}

.portrait-bento {
  grid-column: 2 / 3;
  grid-row: 1 / 4;
  padding: 0;
  position: relative;
  overflow: hidden;
  min-height: 540px;
  border-color: rgba(244, 114, 182, 0.28);
}

.portrait-img {
  width: 100%;
  height: 100%;
  min-height: 540px;
  object-fit: cover;
  display: block;
}

.portrait-fallback {
  width: 100%;
  height: 100%;
  min-height: 540px;
  background: radial-gradient(circle at 50% 35%, #3b1d5e, #120b1d 75%);
}

.portrait-overlay {
  position: absolute;
  inset: auto 0 0 0;
  padding: 48px 20px 20px 20px;
  background: linear-gradient(to top, rgba(7, 5, 12, 0.96) 0%, rgba(7, 5, 12, 0.72) 62%, transparent 100%);
  text-align: center;
}

.portrait-spark {
  font-size: 0.75rem;
  color: #f472b6;
  margin-bottom: 4px;
}

.portrait-name {
  margin: 0;
  font-size: 2rem;
  font-weight: 700;
  letter-spacing: -0.02em;
  color: #ffffff;
}

.portrait-sub {
  margin: 6px 0 4px 0;
  font-size: 0.65rem;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: #d8b4fe;
}

.portrait-year {
  font-size: 0.68rem;
  letter-spacing: 0.2em;
  color: #a1a1aa;
}

.exp-bento {
  grid-column: 3 / 4;
  grid-row: 1 / 3;
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
  gap: 14px;
}

.edu-bento {
  grid-column: 1 / 2;
  grid-row: 3 / 5;
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.goals-bento {
  grid-column: 3 / 4;
  grid-row: 3 / 5;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 14px;
}

.year-bento {
  grid-column: 1 / 2;
  grid-row: 5 / 6;
  display: flex;
  align-items: center;
  justify-content: flex-start;
  gap: 16px;
}

.hobbies-bento {
  grid-column: 2 / 3;
  grid-row: 4 / 6;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.cta-bento {
  grid-column: 3 / 4;
  grid-row: 5 / 6;
  background: linear-gradient(145deg, rgba(59, 18, 86, 0.92) 0%, rgba(24, 12, 38, 0.96) 100%);
  border-color: rgba(244, 114, 182, 0.35);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 12px;
}

.gallery-bento {
  grid-column: 1 / -1;
  grid-row: 6 / 7;
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.eyebrow-tag {
  margin: 0;
  font-size: 0.66rem;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: #c084fc;
}

.hero-headline {
  margin: 6px 0 10px 0;
  font-size: 1.85rem;
  line-height: 1.15;
  font-weight: 700;
  color: #ffffff;
}

.hero-headline em {
  font-family: Georgia, "Times New Roman", serif;
  font-style: italic;
  font-weight: 400;
  color: #f472b6;
}

.body-copy {
  margin: 0;
  font-size: 0.82rem;
  color: #cbd5e1;
}

/* Flexbox pill navigation */
.pill-nav {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 7px;
  margin-top: 6px;
}

.pill-nav a {
  text-decoration: none;
  font-size: 0.66rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #f3e8ff;
  background-color: rgba(168, 85, 247, 0.14);
  border: 1px solid rgba(216, 180, 254, 0.28);
  border-radius: 6px;
  padding: 5px 9px;
}

.pill-nav a:hover {
  background-color: rgba(225, 29, 72, 0.28);
  border-color: #fb7185;
  color: #ffffff;
}

.card-title {
  margin: 4px 0 0 0;
  font-size: 1.35rem;
  line-height: 1.2;
  font-weight: 700;
  color: #ffffff;
}

.card-title em {
  font-family: Georgia, "Times New Roman", serif;
  font-style: italic;
  font-weight: 400;
  color: #f472b6;
}

/* Flexbox rows for list items */
.diamond-list {
  list-style: none;
  margin: 4px 0 0 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.diamond-list li {
  display: flex;
  align-items: flex-start;
  gap: 8px;
  font-size: 0.78rem;
  color: #d8d0e8;
}

.diamond-icon {
  color: #c084fc;
  font-size: 0.72rem;
  line-height: 1.45;
  flex: 0 0 auto;
}

.edu-table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 4px;
  font-size: 0.74rem;
}

.edu-table th {
  text-align: left;
  font-size: 0.62rem;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: #a78bfa;
  padding: 6px 4px;
  border-bottom: 1px solid rgba(168, 85, 247, 0.25);
}

.edu-table td {
  padding: 8px 4px;
  color: #e2dcf0;
  border-bottom: 1px solid rgba(255, 255, 255, 0.06);
  vertical-align: top;
}

.ring-emblem {
  width: 78px;
  height: 78px;
  margin: 4px auto;
  border-radius: 50%;
  border: 1px solid rgba(192, 132, 252, 0.55);
  box-shadow: 0 0 24px rgba(168, 85, 247, 0.32), inset 0 0 16px rgba(244, 114, 182, 0.18);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  font-size: 0.64rem;
  line-height: 1.25;
  color: #f3e8ff;
}

.goal-steps {
  display: flex;
  flex-direction: column;
  gap: 8px;
  font-size: 0.76rem;
  color: #d8d0e8;
}

.big-year {
  font-size: 1.55rem;
  font-weight: 800;
  line-height: 1.05;
  color: #f472b6;
  flex: 0 0 auto;
}

.year-caption {
  font-size: 0.64rem;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: #cbd5e1;
}

.cta-heading {
  margin: 0;
  font-size: 1.2rem;
  line-height: 1.2;
  font-weight: 700;
  color: #ffffff;
}

.cta-heading em {
  font-family: Georgia, "Times New Roman", serif;
  font-style: italic;
  font-weight: 400;
  color: #f472b6;
}

.cta-footer-row {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  font-size: 0.64rem;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: #d8b4fe;
}

.cta-footer-row a {
  color: #fda4af;
  text-decoration: none;
  font-weight: 700;
}

/* Responsive CSS Grid matrix for gallery cards */
.gallery-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
  gap: 14px;
}

/* Flexbox inside each gallery card */
.gallery-card {
  background-color: rgba(15, 10, 24, 0.9);
  border: 1px solid rgba(168, 85, 247, 0.24);
  border-radius: 12px;
  padding: 10px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 8px;
}

.gallery-card img {
  width: 100%;
  height: 170px;
  object-fit: cover;
  border-radius: 8px;
  display: block;
}

.gallery-cap {
  margin: 0;
  font-size: 0.74rem;
  color: #d8b4fe;
}

@media (max-width: 920px) {
  .bento-wrap {
    grid-template-columns: 1fr;
    grid-auto-rows: auto;
  }

  .hero-bento,
  .portrait-bento,
  .exp-bento,
  .edu-bento,
  .goals-bento,
  .year-bento,
  .hobbies-bento,
  .cta-bento,
  .gallery-bento {
    grid-column: 1 / -1;
    grid-row: auto;
  }

  .portrait-bento,
  .portrait-img,
  .portrait-fallback {
    min-height: 360px;
  }
}
"""

(CSS_DIR / "flexbox-grid.css").write_text(combined_css, encoding="utf-8")
(CSS_DIR / "grid.css").write_text(combined_css, encoding="utf-8")

portrait_file = "gym.jpg" if (INTRO_DIR / "gym.jpg").exists() else ""
portrait_html = (
    f'<img src="{portrait_file}" alt="Carlrich Lauren Nipas Dela Cruz" class="portrait-img">'
    if portrait_file
    else '<div class="portrait-fallback"></div>'
)

gallery_candidates = [
    ("setup.jpg", "Dual-monitor streaming & coding desk setup"),
    ("immo_3.png", "Valorant Immortal 3 rank milestone"),
    ("stream.jpg", "TikTok Live stream & gameplay overlay"),
    ("gym.jpg", "Daily strength & PPL training log"),
]
gallery_cards = []
for fname, cap in gallery_candidates:
    if (INTRO_DIR / fname).exists():
        gallery_cards.append(
            f'        <div class="gallery-card">\n'
            f'          <img src="{fname}" alt="{cap}">\n'
            f'          <p class="gallery-cap">{cap}</p>\n'
            f'        </div>'
        )
gallery_html = "\n".join(gallery_cards)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Personal Profile Web Page of Carlrich Lauren Nipas Dela Cruz</title>
  <link rel="stylesheet" href="css/flexbox-grid.css">
</head>
<body id="top">
  <main class="bento-wrap" id="about">
    <section class="bento-box hero-bento">
      <div>
        <p class="eyebrow-tag">&#10022; FREAKURR / CHU</p>
        <h1 class="hero-headline">Building secure <em>software</em>, crafting digital experiences.</h1>
        <p class="body-copy">3rd-year BSCS-SF student at Asia Pacific College in Para&ntilde;aque City, Philippines. Focused on cybersecurity, simulation modeling, video editing, and disciplined training.</p>
      </div>
      <nav class="pill-nav" aria-label="Section links">
        <a href="#about">About &#8599;</a>
        <a href="#education">Education &#8599;</a>
        <a href="#experience">Projects &#8599;</a>
        <a href="#hobbies">Hobbies &#8599;</a>
        <a href="#goals">Goals &#8599;</a>
        <a href="#gallery">Gallery &#8599;</a>
      </nav>
    </section>

    <section class="bento-box portrait-bento">
      {portrait_html}
      <div class="portrait-overlay">
        <div class="portrait-spark">&#10022;</div>
        <h2 class="portrait-name">Carlrich</h2>
        <p class="portrait-sub">CARLRICH LAUREN NIPAS DELA CRUZ<br>PERSONAL PROFILE WEB PAGE &middot; CHU / FREAKURR</p>
        <div class="portrait-year">2026</div>
      </div>
    </section>

    <section class="bento-box exp-bento" id="experience">
      <div>
        <p class="eyebrow-tag">/ IT EXPERIENCE</p>
        <h2 class="card-title">Core builds &amp; <em>technical projects.</em></h2>
      </div>
      <ul class="diamond-list">
        <li><span class="diamond-icon">&#10022;</span><span>AES-Encrypted File Vault (&ldquo;Jester&apos;s Hat&rdquo;) &ndash; Python &amp; Tkinter group project</span></li>
        <li><span class="diamond-icon">&#10022;</span><span>Social Network Misinformation Cascade Simulation (MODESIM) &ndash; Python agent-based modeling project</span></li>
        <li><span class="diamond-icon">&#10022;</span><span>Vulnerability Assessment &amp; Web/Database Projects &ndash; Kali Linux / Greenbone (OpenVAS), MySQL Workbench, React &amp; Vite</span></li>
      </ul>
    </section>

    <section class="bento-box edu-bento" id="education">
      <div>
        <p class="eyebrow-tag">/ EDUCATION &amp; ACHIEVEMENTS</p>
        <h2 class="card-title">Academic path &amp; <em>credentials.</em></h2>
      </div>
      <table class="edu-table">
        <thead>
          <tr>
            <th>Program / Credential</th>
            <th>Institution</th>
            <th>Period</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>BSCS-SF (Cybersecurity &amp; Forensics)</td>
            <td>Asia Pacific College</td>
            <td>2024&ndash;present</td>
          </tr>
          <tr>
            <td>Senior High School Graduate</td>
            <td>Universal College of Para&ntilde;aque</td>
            <td>Completed</td>
          </tr>
          <tr>
            <td>Notion Essentials Certification Badge</td>
            <td>Notion</td>
            <td>Sept 2025</td>
          </tr>
        </tbody>
      </table>
    </section>

    <section class="bento-box goals-bento" id="goals">
      <div>
        <p class="eyebrow-tag">/ GOALS IN LIFE / DREAM</p>
        <div class="ring-emblem">
          <span>Security</span>
          <span>Craft</span>
          <span>Discipline</span>
        </div>
      </div>
      <div class="goal-steps">
        <div>1. Grow as a computer science and cybersecurity professional while building impactful software and creative projects</div>
        <div>2. Stay consistent in fitness, content creation, and technical craftsmanship while aiming big in tech</div>
      </div>
    </section>

    <section class="bento-box year-bento">
      <div class="big-year">20<br>26</div>
      <div class="year-caption">CONSISTENCY IN CODE, STRENGTH &amp; CREATION.</div>
    </section>

    <section class="bento-box hobbies-bento" id="hobbies">
      <div>
        <p class="eyebrow-tag">/ HOBBIES &amp; INTERESTS</p>
      </div>
      <ul class="diamond-list">
        <li><span class="diamond-icon">&#10022;</span><span>Weightlifting, powerlifting &amp; Push-Pull-Legs (PPL) training</span></li>
        <li><span class="diamond-icon">&#10022;</span><span>Competitive Valorant (Immortal 3), Minecraft Java Edition &amp; TikTok Live streaming (@freakurr)</span></li>
        <li><span class="diamond-icon">&#10022;</span><span>Short-form video editing with CapCut &amp; Canva, PC building &amp; Pok&eacute;mon (Gengar)</span></li>
      </ul>
    </section>

    <section class="bento-box cta-bento">
      <h2 class="cta-heading">Let&apos;s build something <em>extraordinary.</em></h2>
      <div class="cta-footer-row">
        <span>ASIA PACIFIC COLLEGE</span>
        <a href="#gallery">VIEW GALLERY &#8599;</a>
      </div>
    </section>

    <section class="bento-box gallery-bento" id="gallery">
      <div>
        <p class="eyebrow-tag">/ PICTURE GALLERY</p>
        <h2 class="card-title">Visual <em>snapshots.</em></h2>
      </div>
      <div class="gallery-grid">
{gallery_html}
      </div>
    </section>
  </main>
</body>
</html>
"""

subprocess.run(["git", "checkout", "feature/css-flexbox-grid"], cwd=REPO_ROOT, check=True)
(INTRO_DIR / "index.html").write_text(html, encoding="utf-8")
subprocess.run(["git", "add", "."], cwd=REPO_ROOT, check=True)
subprocess.run(
    ["git", "commit", "-m", "Wk03 Day 02 Task 05: Combine css-flexbox and css-grid on feature/css-flexbox-grid"],
    cwd=REPO_ROOT,
    check=False,
)
subprocess.run(["git", "push", "-u", "origin", "feature/css-flexbox-grid"], cwd=REPO_ROOT, check=True)
print("Combined CSS Flexbox and CSS Grid on feature/css-flexbox-grid and pushed.")

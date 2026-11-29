from pathlib import Path
import subprocess

REPO_ROOT = Path(__file__).resolve().parent
INTRO_DIR = REPO_ROOT / "introduction"
INTRO_DIR.mkdir(parents=True, exist_ok=True)

images = [
    ("gym.jpg", "Carlrich Lauren Nipas Dela Cruz gym mirror photo"),
    ("setup.jpg", "Dual-monitor streaming and gaming desk setup"),
    ("immo_3.png", "Valorant Immortal 3 rank screen"),
    ("stream.jpg", "Livestream overlay and gameplay view"),
]

gallery_items = []
for fname, alt in images:
    if (INTRO_DIR / fname).exists():
        gallery_items.append(
            f'      <div class="flex-card gallery-item">\n'
            f'        <img src="{fname}" alt="{alt}" class="gallery-img">\n'
            f'        <p class="gallery-label">{fname}</p>\n'
            f'      </div>'
        )
    else:
        gallery_items.append(
            f'      <div class="flex-card gallery-item">\n'
            f'        <p class="gallery-label">{alt} ({fname})</p>\n'
            f'      </div>'
        )

gallery_block = "\n".join(gallery_items)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Personal Profile Web Page of Carlrich Lauren Nipas Dela Cruz</title>
  <style>
    * {{
      box-sizing: border-box;
    }}
    body {{
      margin: 0;
      padding: 24px 16px;
      font-family: Arial, sans-serif;
      line-height: 1.6;
      background-color: #12091f;
      color: #f5ecff;
    }}
    .page-container {{
      max-width: 960px;
      margin: 0 auto;
      display: flex;
      flex-direction: column;
      gap: 18px;
    }}
    .header-box {{
      background-color: #1e1035;
      border: 1px solid #5a2d82;
      border-left: 6px solid #e11d48;
      border-radius: 10px;
      padding: 20px 24px;
      display: flex;
      flex-direction: column;
      gap: 12px;
    }}
    h1 {{
      margin: 0;
      font-size: 1.55rem;
      color: #ffffff;
    }}
    h2 {{
      margin: 0 0 8px 0;
      font-size: 1.2rem;
      color: #fb7185;
    }}
    .nav-row {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
    }}
    .nav-row a {{
      color: #f472b6;
      text-decoration: none;
      background-color: #2a1548;
      border: 1px solid #6b369c;
      padding: 6px 12px;
      border-radius: 6px;
      font-weight: bold;
      font-size: 0.92rem;
    }}
    .nav-row a:hover {{
      background-color: #3b1e63;
      color: #ffffff;
    }}
    .flex-row {{
      display: flex;
      flex-wrap: wrap;
      gap: 18px;
    }}
    .flex-card {{
      flex: 1 1 280px;
      background-color: #190e2b;
      border: 1px solid #472269;
      border-radius: 10px;
      padding: 18px 22px;
    }}
    ul {{
      margin: 0;
      padding-left: 20px;
    }}
    li {{
      margin-bottom: 6px;
    }}
    .gallery-box {{
      background-color: #190e2b;
      border: 1px solid #472269;
      border-radius: 10px;
      padding: 18px 22px;
    }}
    .gallery-flex {{
      display: flex;
      flex-wrap: wrap;
      gap: 14px;
      margin-top: 10px;
    }}
    .gallery-item {{
      flex: 1 1 210px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      padding: 10px;
      background-color: #22133a;
    }}
    .gallery-img {{
      width: 100%;
      height: 190px;
      object-fit: cover;
      border-radius: 6px;
      border: 1px solid #e11d48;
    }}
    .gallery-label {{
      margin: 8px 0 0 0;
      font-size: 0.88rem;
      color: #e9d5ff;
      word-break: break-word;
    }}
  </style>
</head>
<body>
  <div class="page-container">
    <div class="header-box">
      <h1>Personal Profile Web Page of Carlrich Lauren Nipas Dela Cruz</h1>
      <div class="nav-row">
        <a href="#about">About Me</a>
        <a href="#education">Education</a>
        <a href="#experience">IT Experience</a>
        <a href="#hobbies">Hobbies</a>
        <a href="#goals">Goals</a>
        <a href="#gallery">Picture Gallery</a>
      </div>
    </div>

    <div class="flex-row">
      <div class="flex-card" id="about">
        <h2>About Me</h2>
        <p>3rd-year BSCS-SF student at Asia Pacific College in Para&ntilde;aque City, focusing on cybersecurity, software development, fitness, and content creation.</p>
      </div>

      <div class="flex-card" id="goals">
        <h2>Goals In Life / Dream</h2>
        <p>Grow as a computer science and cybersecurity professional, build impactful software and creative projects, and stay consistent in fitness and tech.</p>
      </div>
    </div>

    <div class="flex-row">
      <div class="flex-card" id="education">
        <h2>Education</h2>
        <ul>
          <li>BS Computer Science specializing in Cybersecurity and Forensics (BSCS-SF) &ndash; Asia Pacific College</li>
          <li>Senior High School Graduate &ndash; Universal College of Para&ntilde;aque</li>
        </ul>
      </div>

      <div class="flex-card" id="experience">
        <h2>IT Experience</h2>
        <ul>
          <li>Jester&apos;s Hat &ndash; Python &amp; Tkinter AES file encryption project</li>
          <li>MODESIM &ndash; Python agent-based social network misinformation simulation</li>
          <li>Security labs and web/database projects using Kali Linux, Greenbone, MySQL, React, and Vite</li>
        </ul>
      </div>

      <div class="flex-card" id="hobbies">
        <h2>Hobbies</h2>
        <ul>
          <li>Weightlifting, powerlifting, and Push-Pull-Legs (PPL) gym training</li>
          <li>Competitive Valorant, Minecraft Java Edition, and TikTok Live streaming (@freakurr)</li>
          <li>Video editing, PC hardware, and Pok&eacute;mon</li>
        </ul>
      </div>
    </div>

    <div class="gallery-box" id="gallery">
      <h2>Picture Gallery</h2>
      <div class="gallery-flex">
{gallery_block}
      </div>
    </div>
  </div>
</body>
</html>
"""

subprocess.run(["git", "checkout", "feature/css-flexbox"], cwd=REPO_ROOT, check=True)
(INTRO_DIR / "index.html").write_text(html, encoding="utf-8")
subprocess.run(["git", "add", "."], cwd=REPO_ROOT, check=True)
subprocess.run(
    ["git", "commit", "-m", "Wk03 Day 01 Task 04: Update personal profile website to use flexbox"],
    cwd=REPO_ROOT,
    check=False,
)
subprocess.run(["git", "push", "-u", "origin", "feature/css-flexbox"], cwd=REPO_ROOT, check=True)
print("Updated introduction/index.html with Flexbox on feature/css-flexbox and pushed.")

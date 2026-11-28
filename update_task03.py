from pathlib import Path
import shutil
import subprocess

REPO_ROOT = Path(__file__).resolve().parent
INTRO_DIR = REPO_ROOT / "introduction"
INTRO_DIR.mkdir(parents=True, exist_ok=True)

IMAGES = [
    (
        "gym.jpg",
        "Carlrich Lauren Nipas Dela Cruz taking a gym mirror photo beside cable machines",
        "Gym & Strength Training",
    ),
    (
        "setup.jpg",
        "Dual-monitor gaming and streaming desk setup with ring light and webcam",
        "Dual-Monitor & Streaming Desk",
    ),
    (
        "immo_3.png",
        "Valorant career screen showing Immortal 3 rank #4,644 and match history",
        "Valorant Immortal 3 Career",
    ),
    (
        "stream.jpg",
        "Livestream overlay showing camera view, Immortal 3 badge, and Valorant lobby",
        "Stream & Rank Overlay",
    ),
]

# Copy images into introduction/ if they exist in repo root or parent folder
for filename, _, _ in IMAGES:
    dst = INTRO_DIR / filename
    if not dst.exists():
        for candidate in [REPO_ROOT / filename, REPO_ROOT.parent / filename]:
            if candidate.exists():
                shutil.copy2(candidate, dst)
                break

cards_html = "\n".join(
    f"""        <div class="gallery-card" id="card-{Path(fname).stem}">
          <img src="{fname}" alt="{alt}" title="{caption}" class="gallery-img" width="400" height="230">
          <p class="gallery-caption"><span class="inline-tag">{caption}</span> — {alt}</p>
        </div>"""
    for fname, alt, caption in IMAGES
)

html = f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Personal Profile Web Page of Carlrich Lauren Nipas Dela Cruz">
  <meta name="author" content="Carlrich Lauren Nipas Dela Cruz">
  <title>Personal Profile - Carlrich Lauren Nipas Dela Cruz</title>
  <style>
    body {{
      font-family: Arial, sans-serif;
      line-height: 1.6;
      margin: 0;
      padding: 24px 16px;
      background-color: #0e0916;
      color: #f3e8ff;
    }}
    .page-wrapper {{
      max-width: 880px;
      margin: 0 auto;
    }}
    #top-header {{
      background-color: #191028;
      border: 1px solid #4c286e;
      border-left: 5px solid #e11d48;
      border-radius: 10px;
      padding: 20px 24px;
      margin-bottom: 18px;
    }}
    h1 {{
      margin: 0 0 10px 0;
      font-size: 1.55rem;
      color: #ffffff;
    }}
    h2 {{
      margin-top: 0;
      font-size: 1.2rem;
      color: #fb7185;
      border-bottom: 1px solid #3b1e54;
      padding-bottom: 6px;
    }}
    .nav-bar a {{
      color: #f472b6;
      text-decoration: none;
      font-weight: bold;
      margin-right: 14px;
    }}
    .nav-bar a:hover {{
      text-decoration: underline;
    }}
    .content-card {{
      background-color: #150d22;
      border: 1px solid #3b1e54;
      border-radius: 10px;
      padding: 18px 24px;
      margin-bottom: 16px;
    }}
    .accent-text {{
      color: #f43f5e;
      font-weight: bold;
    }}
    .inline-tag {{
      color: #fda4af;
      font-weight: bold;
    }}
    a {{
      color: #e879f9;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      margin-top: 10px;
    }}
    th, td {{
      border: 1px solid #4c286e;
      padding: 10px 12px;
      text-align: left;
    }}
    th {{
      background-color: #25133d;
      color: #fda4af;
    }}
    ul, ol {{
      padding-left: 22px;
      margin-bottom: 0;
    }}
    li {{
      margin-bottom: 6px;
    }}
    .gallery-grid {{
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 14px;
      margin-top: 12px;
    }}
    .gallery-card {{
      background-color: #1d1230;
      border: 1px solid #4c286e;
      border-radius: 8px;
      padding: 10px;
    }}
    .gallery-img {{
      width: 100%;
      height: 230px;
      object-fit: cover;
      border: 1px solid #e11d48;
      border-radius: 6px;
      display: block;
    }}
    .gallery-caption {{
      margin: 8px 0 0 0;
      font-size: 0.9rem;
      color: #e9d5ff;
    }}
  </style>
</head>
<body>
  <div class="page-wrapper" id="profile-container">

    <div id="top-header" class="content-card">
      <h1 id="main-heading" title="Student Profile Heading">
        Personal Profile Web Page of Carlrich Lauren Nipas Dela Cruz
        (<span class="accent-text">Chu</span> / <span class="accent-text">Freakurr</span>)
      </h1>
      <div class="nav-bar" id="section-nav">
        <a href="#about-section" title="Go to About Me">About Me</a>
        <a href="#education-section" title="Go to Education and Achievements">Education</a>
        <a href="#experience-section" title="Go to IT Experience">IT Experience</a>
        <a href="#hobbies-section" title="Go to Hobbies and Interests">Hobbies</a>
        <a href="#goals-section" title="Go to Goals">Goals</a>
        <a href="#gallery-section" title="Go to Picture Gallery">Picture Gallery</a>
      </div>
    </div>

    <div id="about-section" class="content-card">
      <h2>About Me</h2>
      <p id="about-bio">
        3rd-year <span class="accent-text">BSCS-SF</span> student at
        <a href="https://www.apc.edu.ph/" target="_blank" rel="noopener noreferrer" title="Asia Pacific College Official Website">Asia Pacific College</a>
        in Parañaque City, Philippines. I enjoy building software, working on cybersecurity and simulation projects, editing short-form videos, and training consistently.
      </p>
    </div>

    <div id="education-section" class="content-card">
      <h2>Education / Achievements</h2>
      <table id="education-table">
        <thead>
          <tr>
            <th scope="col">Program / Credential</th>
            <th scope="col">Institution / Issuer</th>
            <th scope="col">Period</th>
          </tr>
        </thead>
        <tbody>
          <tr class="edu-row">
            <td>BS Computer Science specializing in Cybersecurity and Forensics (BSCS-SF)</td>
            <td>Asia Pacific College</td>
            <td>2024–present</td>
          </tr>
          <tr class="edu-row">
            <td>Senior High School Graduate</td>
            <td>Universal College of Parañaque</td>
            <td>Completed</td>
          </tr>
          <tr class="edu-row">
            <td>Notion Essentials Certification Badge</td>
            <td>Notion</td>
            <td>September 2025</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div id="experience-section" class="content-card">
      <h2>IT Experience</h2>
      <ul id="experience-list">
        <li><span class="inline-tag">AES-Encrypted File Vault ("Jester's Hat")</span> – Python &amp; Tkinter group project</li>
        <li><span class="inline-tag">Social Network Misinformation Cascade Simulation (MODESIM)</span> – Python agent-based modeling project</li>
        <li><span class="inline-tag">Vulnerability Assessment &amp; Web/Database Projects</span> – Kali Linux / Greenbone (OpenVAS), MySQL Workbench, React &amp; Vite</li>
      </ul>
    </div>

    <div id="hobbies-section" class="content-card">
      <h2>Hobbies &amp; Interests</h2>
      <ul id="hobbies-list">
        <li>Weightlifting, powerlifting, and Push-Pull-Legs (PPL) training</li>
        <li>Competitive Valorant, Minecraft Java Edition, and TikTok Live streaming (<a href="https://www.tiktok.com/@freakurr" target="_blank" rel="noopener noreferrer" title="TikTok Profile @freakurr">@freakurr</a>)</li>
        <li>Short-form video editing with CapCut and Canva, PC building, and Pokémon (especially Gengar)</li>
      </ul>
    </div>

    <div id="goals-section" class="content-card">
      <h2>Goals In Life / Dream</h2>
      <ol id="goals-list">
        <li>Grow as a computer science and cybersecurity professional while building impactful software and creative projects</li>
        <li>Stay consistent in fitness, content creation, and technical craftsmanship while aiming big in tech</li>
      </ol>
    </div>

    <div id="gallery-section" class="content-card">
      <h2>Picture Gallery</h2>
      <div class="gallery-grid" id="photo-gallery">
{cards_html}
      </div>
    </div>

  </div>
</body>
</html>
"""

(INTRO_DIR / "index.html").write_text(html, encoding="utf-8")

subprocess.run(["git", "checkout", "main"], cwd=REPO_ROOT, check=True)
subprocess.run(["git", "add", "."], cwd=REPO_ROOT, check=True)
subprocess.run(
    ["git", "commit", "-m", "Wk02 Day 02 Task 03: Customize introduction/index.html with HTML attributes"],
    cwd=REPO_ROOT,
    check=False,
)
subprocess.run(["git", "push", "origin", "main"], cwd=REPO_ROOT, check=True)
print("Updated introduction/index.html and pushed to origin/main.")

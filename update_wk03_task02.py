from pathlib import Path
import subprocess

REPO_ROOT = Path(__file__).resolve().parent
INTRO_DIR = REPO_ROOT / "introduction"
INTRO_DIR.mkdir(parents=True, exist_ok=True)

images_section = ""
for fname, alt in [
    ("gym.jpg", "Carlrich Lauren Nipas Dela Cruz gym mirror photo"),
    ("setup.jpg", "Dual-monitor streaming and gaming desk setup"),
    ("immo_3.png", "Valorant Immortal 3 rank screen"),
    ("stream.jpg", "Livestream overlay and gameplay view"),
]:
    if (INTRO_DIR / fname).exists():
        images_section += f'    <p><img src="{fname}" alt="{alt}" width="320"></p>\n'

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Personal Profile Web Page of Carlrich Lauren Nipas Dela Cruz</title>
</head>
<body>
  <h1>Personal Profile Web Page of Carlrich Lauren Nipas Dela Cruz</h1>

  <h2>About Me</h2>
  <p>3rd-year BSCS-SF student at Asia Pacific College in Para&ntilde;aque City, Philippines, focusing on cybersecurity, software development, fitness, and content creation.</p>

  <h2>Education</h2>
  <ul>
    <li>BS Computer Science specializing in Cybersecurity and Forensics (BSCS-SF) &ndash; Asia Pacific College</li>
    <li>Senior High School Graduate &ndash; Universal College of Para&ntilde;aque</li>
  </ul>

  <h2>IT Experience</h2>
  <ul>
    <li>Jester&apos;s Hat &ndash; Python &amp; Tkinter AES file encryption project</li>
    <li>MODESIM &ndash; Python agent-based social network misinformation simulation</li>
    <li>Security labs and web/database projects using Kali Linux, Greenbone, MySQL, React, and Vite</li>
  </ul>

  <h2>Hobbies</h2>
  <ul>
    <li>Weightlifting, powerlifting, and Push-Pull-Legs (PPL) gym training</li>
    <li>Competitive Valorant, Minecraft Java Edition, and TikTok Live streaming (@freakurr)</li>
    <li>Video editing, PC hardware, and Pok&eacute;mon</li>
  </ul>

  <h2>Goals In Life / Dream</h2>
  <p>Grow as a computer science and cybersecurity professional, build impactful software and creative projects, and stay consistent in fitness and tech.</p>

  <h2>Picture Gallery</h2>
{images_section.rstrip()}
</body>
</html>
"""

(INTRO_DIR / "index.html").write_text(html, encoding="utf-8")

subprocess.run(["git", "checkout", "main"], cwd=REPO_ROOT, check=True)
subprocess.run(["git", "add", "."], cwd=REPO_ROOT, check=True)
subprocess.run(
    ["git", "commit", "-m", "Wk03 Day 01 Task 02: Update main branch introduction/index.html with personal profile content"],
    cwd=REPO_ROOT,
    check=False,
)
subprocess.run(["git", "push", "origin", "main"], cwd=REPO_ROOT, check=True)
print("Updated introduction/index.html on main and pushed to origin/main.")

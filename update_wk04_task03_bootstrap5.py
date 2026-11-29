from pathlib import Path
import subprocess

REPO_ROOT = Path(__file__).resolve().parent
INTRO_DIR = REPO_ROOT / "introduction"
INTRO_DIR.mkdir(parents=True, exist_ok=True)

subprocess.run(["git", "checkout", "main"], cwd=REPO_ROOT, check=True)
subprocess.run(["git", "add", "."], cwd=REPO_ROOT, check=True)
subprocess.run(
    ["git", "commit", "-m", "Wk04 Day 02 Task 03: Save script before creating feature/bootstrap5"],
    cwd=REPO_ROOT,
    check=False,
)
subprocess.run(["git", "push", "origin", "main"], cwd=REPO_ROOT, check=False)

subprocess.run(["git", "checkout", "-B", "feature/bootstrap5", "main"], cwd=REPO_ROOT, check=True)

gallery_items = [
    ("gym.jpg", "Carlrich Lauren Nipas Dela Cruz gym photo"),
    ("setup.jpg", "Streaming and coding desk setup"),
    ("immo_3.png", "Valorant Immortal 3 rank screenshot"),
    ("stream.jpg", "Livestream gameplay view"),
]

gallery_cols = []
for fname, alt in gallery_items:
    if (INTRO_DIR / fname).exists():
        gallery_cols.append(
            f'          <div class="col-12 col-sm-6 col-lg-3">\n'
            f'            <div class="card h-100 bg-dark text-light border-secondary">\n'
            f'              <img src="{fname}" alt="{alt}" class="card-img-top" style="height: 180px; object-fit: cover;">\n'
            f'              <div class="card-body p-2">\n'
            f'                <p class="card-text small text-light-emphasis mb-0">{fname}</p>\n'
            f'              </div>\n'
            f'            </div>\n'
            f'          </div>'
        )
    else:
        gallery_cols.append(
            f'          <div class="col-12 col-sm-6 col-lg-3">\n'
            f'            <div class="card h-100 bg-dark text-light border-secondary">\n'
            f'              <div class="card-body p-3">\n'
            f'                <p class="card-text small mb-0">{alt} ({fname})</p>\n'
            f'              </div>\n'
            f'            </div>\n'
            f'          </div>'
        )

gallery_html = "\n".join(gallery_cols)

bootstrap_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Personal Profile Web Page of Carlrich Lauren Nipas Dela Cruz</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-black text-light py-4">
  <div class="container">
    <div class="card bg-dark text-light border-secondary mb-4 shadow-sm">
      <div class="card-body p-4">
        <div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-3">
          <h1 class="h3 mb-0 fw-bold">Personal Profile Web Page of Carlrich Lauren Nipas Dela Cruz</h1>
          <span class="badge text-bg-danger">Bootstrap 5</span>
        </div>
        <nav class="nav nav-pills flex-wrap gap-2" aria-label="Profile sections">
          <a class="nav-link active bg-danger text-white" href="#about">About Me</a>
          <a class="nav-link bg-secondary-subtle text-dark fw-semibold" href="#goals">Goals</a>
          <a class="nav-link bg-secondary-subtle text-dark fw-semibold" href="#education">Education</a>
          <a class="nav-link bg-secondary-subtle text-dark fw-semibold" href="#experience">IT Experience</a>
          <a class="nav-link bg-secondary-subtle text-dark fw-semibold" href="#hobbies">Hobbies</a>
          <a class="nav-link bg-secondary-subtle text-dark fw-semibold" href="#gallery">Picture Gallery</a>
        </nav>
      </div>
    </div>

    <div class="row g-4 mb-4">
      <div class="col-12 col-md-6" id="about">
        <div class="card h-100 bg-dark text-light border-secondary">
          <div class="card-body p-4">
            <h2 class="h5 text-danger-emphasis fw-bold">About Me</h2>
            <p class="card-text mb-0">3rd-year BSCS-SF student at Asia Pacific College in Para&ntilde;aque City, focusing on cybersecurity, software development, fitness, and content creation.</p>
          </div>
        </div>
      </div>

      <div class="col-12 col-md-6" id="goals">
        <div class="card h-100 bg-dark text-light border-secondary">
          <div class="card-body p-4">
            <h2 class="h5 text-danger-emphasis fw-bold">Goals In Life / Dream</h2>
            <p class="card-text mb-0">Grow as a computer science and cybersecurity professional, build impactful software and creative projects, and stay consistent in fitness and tech.</p>
          </div>
        </div>
      </div>
    </div>

    <div class="row g-4 mb-4">
      <div class="col-12 col-lg-4" id="education">
        <div class="card h-100 bg-dark text-light border-secondary">
          <div class="card-body p-4">
            <h2 class="h5 text-danger-emphasis fw-bold">Education</h2>
            <ul class="mb-0 ps-3">
              <li class="mb-2">BS Computer Science specializing in Cybersecurity and Forensics (BSCS-SF) &ndash; Asia Pacific College</li>
              <li class="mb-0">Senior High School Graduate &ndash; Universal College of Para&ntilde;aque</li>
            </ul>
          </div>
        </div>
      </div>

      <div class="col-12 col-lg-4" id="experience">
        <div class="card h-100 bg-dark text-light border-secondary">
          <div class="card-body p-4">
            <h2 class="h5 text-danger-emphasis fw-bold">IT Experience</h2>
            <ul class="mb-0 ps-3">
              <li class="mb-2">Jester&apos;s Hat &ndash; Python &amp; Tkinter AES file encryption project</li>
              <li class="mb-2">MODESIM &ndash; Python agent-based social network misinformation simulation</li>
              <li class="mb-0">Security labs and web/database projects using Kali Linux, Greenbone, MySQL, React, and Vite</li>
            </ul>
          </div>
        </div>
      </div>

      <div class="col-12 col-lg-4" id="hobbies">
        <div class="card h-100 bg-dark text-light border-secondary">
          <div class="card-body p-4">
            <h2 class="h5 text-danger-emphasis fw-bold">Hobbies</h2>
            <ul class="mb-0 ps-3">
              <li class="mb-2">Weightlifting, powerlifting, and Push-Pull-Legs (PPL) gym training</li>
              <li class="mb-2">Competitive Valorant, Minecraft Java Edition, and TikTok Live streaming (@freakurr)</li>
              <li class="mb-0">Video editing, PC hardware, and Pok&eacute;mon</li>
            </ul>
          </div>
        </div>
      </div>
    </div>

    <div class="card bg-dark text-light border-secondary" id="gallery">
      <div class="card-body p-4">
        <h2 class="h5 text-danger-emphasis fw-bold mb-3">Picture Gallery</h2>
        <div class="row g-3">
{gallery_html}
        </div>
      </div>
    </div>
  </div>
  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
"""

(INTRO_DIR / "index.html").write_text(bootstrap_html, encoding="utf-8")
subprocess.run(["git", "add", "."], cwd=REPO_ROOT, check=True)
subprocess.run(
    ["git", "commit", "-m", "Wk04 Day 02 Task 03: Update personal profile page to use Bootstrap 5"],
    cwd=REPO_ROOT,
    check=False,
)
subprocess.run(["git", "push", "--force-with-lease", "-u", "origin", "feature/bootstrap5"], cwd=REPO_ROOT, check=True)
print("Created feature/bootstrap5 from main, updated introduction/index.html with Bootstrap 5, and pushed.")

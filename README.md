# resume as Code ✨

> **Infrastructure-as-Code for your resume**. Single YAML source of truth,
> automatic multi-format generation, version-controlled career history.

[![Build Status](https://github.com/Esysc/resume-as-code/actions/workflows/deploy.yml/badge.svg)](https://github.com/Esysc/resume-as-code/actions/workflows/deploy.yml)
[![GitHub Pages](https://img.shields.io/badge/demo-live-brightgreen)](https://esysc.github.io/resume-as-code/)
![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.12+-blue.svg)
![Node.js](https://img.shields.io/badge/node-24+-blue.svg)

![Screenshot](docs/screenshot.png)

## 🎯 Why Resume as Code?

Traditional resume builders force you into templates and web UIs.
Resume as Code treats your resume like **infrastructure**:

- **Single Source of Truth** — Edit YAML once, generate everywhere
- **Version Control** — Git history of your career evolution
- **Multi-Language** — Single data, multiple languages (EN/FR out of the box)
- **Automation** — GitHub Actions auto-generates on every commit
- **Same look everywhere** — One layout feeds the web app, the HTML and the PDF
- **Modern Stack** — Python backend + React frontend
- **Multi-Format** — HTML / JSON / PDF from the same source
- **Privacy Controls** — The public JSON drops the phone and hides the email

### The Philosophy

```text
Your resume data (YAML) + labels (YAML)
        ↓
Python generators (validate, merge, render)
        ↓
Outputs (HTML, JSON, PDF - one shared layout)
        ↓
GitHub Pages (public) + Git history (version control)
```

## 🚀 Quick Start

### 1. Fork or Clone

```bash
git clone https://github.com/YOUR_USERNAME/resume-as-code.git
cd resume-as-code
```

### 2. Install Dependencies

```bash
# Virtualenv (system Python is externally managed on macOS and Debian)
python3 -m venv venv
source venv/bin/activate

# Backend (+ the Chromium used to render the PDFs)
pip install -r backend/requirements.txt
playwright install chromium

# Frontend
cd web
npm install
cd ..
```

Or simply:

```bash
make install
```

Once `venv/` exists, the other targets (`generate`, `test`, `lint`, `build`)
use `venv/bin/` automatically; in CI, where dependencies are installed into the
interpreter itself, they fall back to `python`.

### 3. Replace the Sample Data

The repository ships with placeholder data. Edit `cv-data/cv_en.yml`:

```yaml
personal:
  name: Your Name
  email: your@email.com
  phone: "+41 00 000 00 00"
  location:
    city: Your City
    region: Your Country
  linkedin: https://www.linkedin.com/in/your-profile
  github: https://github.com/your-username
  title: Senior Engineer
  headline: Senior Engineer | Cloud Platform & Technical Coordination

summary: >-
  Two or three lines about your role and your technical domain.

competency_groups:
  - id: comp_1
    title: Cloud & Platform
    items:
      - Containerisation, Infrastructure-as-Code, CI/CD pipelines.

experience:
  - id: exp_1
    company: Example Cloud SA
    location: Your City
    period: Since January 2025
    title: Senior Platform Engineer
    highlights:
      - label: Infrastructure & quality
        text: One responsibility you own, with the teams involved.
    environment: Kubernetes, Python, Grafana, AWS, GitOps

education:
  - id: edu_1
    institution: Example Institution
    period: 2006 - 2007
    degree: Sample Degree

skills:
  - Cloud & Platform
  - CI/CD & GitOps

personal_projects:
  - id: proj_1
    repository: https://github.com/your-username/your-project
    date: '2025'
    name: Your Project
    description: What the project does and who uses it.

languages:
  - id: lang_en
    language: English
    level: C2

certifications:
  - id: cert_1
    issuer: Example Issuer
    date: Issued in 2023
    name: Sample Certification

continuous_training:
  - id: train_1
    issuer: Example Issuer
    date: '2023'
    name: Sample Course
```

See [CV_SCHEMA.md](docs/CV_SCHEMA.md) for the complete reference.

### 4. Generate Outputs

```bash
python backend/generate.py
```

Generates, for every language found in `cv-data/`:

- `dist/cv_<lang>.html` — print-ready HTML
- `dist/cv_<lang>.pdf` — PDF rendered by a headless Chromium
- `dist/cv_<lang>.json` — full payload (kept out of the deployed site)
- `web/public/cv_<lang>.json` — sanitized payload served to the web app

### 5. Preview Locally

```bash
# Dev server on port 3000, reads web/public/cv_<lang>.json
cd web && npm run dev
```

### 6. Deploy

Push to GitHub and enable GitHub Pages:

```bash
git add .
git commit -m "Update resume"
git push origin main
```

GitHub Actions automatically:

1. Validates the data and runs the tests
2. Generates HTML/JSON/PDF
3. Builds the React app
4. Deploys `dist/` to GitHub Pages

Your resume is now live at: `https://YOUR_USERNAME.github.io/resume-as-code`

## 📚 Features

### ✅ Current (Stable)

- Multi-language support (EN/FR) with the labels in one YAML file
- Dynamic language selector
- Dark mode toggle
- Sticky in-page navigation, on screen only
- Version control (Git history)
- HTML/JSON/PDF exports sharing one layout
- Client-side "Download PDF" of the page you are reading
- Responsive design
- GitHub Pages deployment
- CI/CD automation
- Privacy controls (phone never published, email shipped obfuscated)
- Complete resume sections: Personal, Summary, Competencies, Experience,
  Education, Certifications, Continuous Training, Languages, Projects

## 🌍 Multi-Language Support

**English is the base language.** Every other language file only contains the
fields that need translating; everything else is inherited from
`cv_en.yml`. The UI labels (section titles, buttons, contact form) live in
`backend/translations.yml`, so they are versioned with the code rather than
with the personal data.

```text
cv-data/cv_en.yml     base data - complete
cv-data/cv_fr.yml     overrides - translated fields only
backend/translations.yml   one block per language (en, fr)
```

### What to Include in Translation Files

| Include (translated) | Exclude (inherited) |
| --- | --- |
| `summary` | `personal` |
| `experience[].title` | `experience[].company` |
| `experience[].highlights[].text` | `experience[].period` |
| `education[].degree` | `education[].institution` |
| `education[].description` | `education[].period` |
| `competency_groups[].title` | `competency_groups[].items` |
| `personal_projects[].description` | `personal_projects[].repository` |
| `continuous_training[].name` | URLs, dates, company names |

### Matching by ID

List items (experience, education, competency groups, projects, certifications,
languages) are merged by their `id` field:

```yaml
# cv-data/cv_en.yml
experience:
  - id: exp_1
    company: Example Cloud SA
    title: Senior Platform Engineer

# cv-data/cv_fr.yml - only override translated fields
experience:
  - id: exp_1
    title: Ingénieur Senior Cloud Plateforme
    # company, period, environment inherited from English
```

### Add a Language

Adding a language is two data files and one line of frontend code.

1. **Add the data file** `cv-data/cv_de.yml` — start with the fields you want
   to translate, keep the same `id`s as in `cv_en.yml`:

   ```yaml
   summary: >-
     Kurzprofil in German, two or three lines.

   experience:
     - id: exp_1
       title: Engineer Senior de la Plateforme
   ```

2. **Add the labels** as a new top-level block in `backend/translations.yml`,
   keeping the same keys as the `en` block:

   ```yaml
   de:
     sections:
       summary: Profile
       competency_groups: Skills and Competencies
       experiences: Professional Experience
       education_certifications: Education & Certifications
       recent_projects: Recent Projects
       languages: Languages
       certifications: Certifications
       continuous_training: Continuing Education
     fields:
       environment: Environment
       select_language: Select language
       download_pdf: Download PDF
     contact:
       contact: Contact
       contact_title: Contact
       contact_intro: Fill in this form to get in touch.
   ```

3. **Offer it in the interface**: add the entry to `AVAILABLE_LANGUAGES` in
   `web/src/utils/cv-data.js`:

   ```javascript
   export const AVAILABLE_LANGUAGES = [
     { code: "en", name: "English" },
     { code: "fr", name: "Français" },
     { code: "de", name: "Deutsch" },
   ];
   ```

   Without this block, the interface keeps the English labels: the generators
   and the frontend fall back to English rather than failing.

4. **Generate and check**: `make generate` writes `cv_de.html`, `cv_de.pdf`
   and both JSON files, and `make test` validates the merge and the schema.

That is all: `backend/generate.py` discovers languages from `cv-data/cv_*.yml`,
and the pre-commit hook and the tests iterate over whatever languages exist.

## 🏗️ Architecture

```text
resume-as-code/
├── cv-data/                    # Your resume data
│   ├── cv_en.yml              # English (base - complete data)
│   └── cv_fr.yml              # French (overrides only)
│
├── backend/                    # Python infrastructure
│   ├── generate.py            # Entry point: one pass per language
│   ├── translations.yml       # UI labels, one block per language
│   ├── parsers/
│   │   ├── yaml_parser.py     # Parse + merge + load labels
│   │   └── schema.py          # Pydantic validation
│   ├── generators/
│   │   ├── html_generator.py  # → print HTML
│   │   ├── json_generator.py  # → JSON (full + public)
│   │   └── pdf_generator.py   # → PDF (headless Chromium + metadata)
│   └── templates/
│       └── cv.html            # Jinja2 layout, also drives the PDF
│
├── web/                        # React frontend
│   ├── src/
│   │   ├── App.jsx            # Loads data, renders the sections
│   │   ├── components/        # Header, Summary, Skills, Experience, ...
│   │   ├── styles/App.css     # Mirrors the print template
│   │   └── utils/
│   │       ├── cv-data.js     # Fetch payload, labels, email decode
│   │       └── pdfExport.js   # Client-side PDF of the page
│   ├── public/
│   │   └── cv_en.json cv_fr.json   # Public payload (generated)
│   └── vite.config.js         # base: /, build outDir: ../dist
│
├── dist/                       # Generated outputs (gitignored)
├── hooks/validate_cv.py        # Pre-commit schema check
└── .github/workflows/
    └── deploy.yml             # Test → build → GitHub Pages
```

The web layout and the print template share the same structure and class
names: change one section, and change it in both `backend/templates/cv.html`
and `web/src/`.

## 🛠️ Tech Stack

| Layer | Technology | Why |
| ----- | ---------- | --- |
| **Data** | YAML | Human-readable, version-controllable |
| **Backend** | Python 3.12+ | Parsing, validation, generation |
| **Validation** | Pydantic | Type safety, schema enforcement |
| **Templates** | Jinja2 | Flexible HTML generation |
| **PDF** | Playwright + Chromium | Real CSS pagination, print media |
| **PDF metadata** | pypdf | Title, author, keywords, dates |
| **Frontend** | React 19 | Modern, component-based |
| **Styling** | Plain CSS | One stylesheet mirroring the print template |
| **Build** | Vite | Fast, modern bundler |
| **Deploy** | GitHub Pages | Free, automated |

## 📖 Documentation

- [GETTING_STARTED.md](docs/GETTING_STARTED.md) — Detailed setup guide
- [CV_SCHEMA.md](docs/CV_SCHEMA.md) — Complete YAML structure
- [FAQ.md](docs/FAQ.md) — Common questions

## 🔄 Workflow Examples

### Example 1: Update the Resume and Auto-Deploy

```bash
# Edit the data
nano cv-data/cv_en.yml

# Commit and push
git add cv-data/cv_en.yml
git commit -m "Update: Added new project"
git push

# ✅ GitHub Actions regenerates HTML/JSON/PDF
# ✅ Your resume is live in ~30 seconds
```

### Example 2: Create a Role-Specific PDF (Local)

```bash
# Branch for a data engineering position
git checkout -b feature/resume-dataeng

# Emphasise data/analytics competencies in cv_en.yml
nano cv-data/cv_en.yml

# Regenerate dist/cv_en.pdf locally (dist/ is gitignored)
make generate

# Send dist/cv_en.pdf to the recruiter, keep the branch local
git checkout main
```

### Example 3: Switch Language on the Public Site

The public page shows a language selector built from the languages that exist
in `cv-data/`:

- English (default)
- Français

Visitors switch on the fly, without reloading the whole site.

## 🎨 Customization

### Change Colors

`web/src/styles/App.css` and the `<style>` block of
`backend/templates/cv.html` share the same variables:

```css
:root {
  --navy: #1e3a8a;    /* Headings, links, accents */
  --text: #374151;    /* Body text */
  --page: #eef2f7;    /* Page background */
  --card: #ffffff;    /* Content card */
}
```

### Change the Print Layout

Edit `backend/templates/cv.html`: it is the Jinja2 template behind both the
generated HTML and the PDF.

### Add a Section

Add the field to `backend/parsers/schema.py`, fill it in `cv-data/cv_en.yml`,
then render it in `backend/templates/cv.html` and in a component under
`web/src/components/`.

## 📦 Deployment

### GitHub Pages (Recommended)

1. Push code to GitHub
2. Enable GitHub Pages in the repository settings
3. GitHub Actions handles generation, build and upload of `dist/`

Your resume is live at: `https://USERNAME.github.io/resume-as-code`

### Other Platforms

The `dist/` folder is fully static — deploy it to Netlify, Vercel, Firebase
Hosting, S3 + CloudFront, or any static host.

## 🔄 Dependency Updates

Renovate reads `renovate.json` in the repository root: updates are grouped per
ecosystem, minor and patch bumps merge on their own once CI is green, and the
Python and Node runtimes stay under manual control. Runs happen inside the
Monday window set by the `schedule` key.

A web console is not how a repository joins Renovate: it only lists
repositories that already run it. Attach the repository from GitHub instead.

- One repository: open `<owner>/<repo>/settings/installations` and install it
  there
- Fresh install: `https://github.com/apps/renovate/installations/new`, then
  pick the repositories (choosing "All repositories" also covers repositories
  created later)
- Existing install: `https://github.com/settings/installations`, then add the
  repository to that installation

No paid plan is required for public or private repositories. If nothing shows
up after the next scheduled window, the app is not installed on the repository;
if Renovate posts an "Action Required" issue instead, `renovate.json` has a
configuration error.

## 🔐 Privacy

- **Private Repo** — Keep the source (and therefore the data) private
- **Public Site** — Only the rendered resume is public
- **Sanitized Payload** — `web/public/cv_<lang>.json` never contains the phone
  or other direct identifiers; the email ships obfuscated and is decoded in the
  browser when the visitor opens the contact form
- **No Server** — Nothing to compromise, the site is static
- **Client-Side PDF** — The "Download PDF" button renders the page in the
  browser; no request leaves it

The full payload with the plain contact details stays in `dist/`, which is
gitignored.

## 🛠️ Development

### Prerequisites

- Python 3.12+
- Node.js 24+
- Git
- A Chromium for PDF rendering (`playwright install chromium`)

### Setup

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/resume-as-code.git
cd resume-as-code

# Install dependencies (Python, Chromium, frontend)
make install

# Generate resume outputs
make generate

# Run tests
make test

# Start development server
make dev
```

### Available Commands

```bash
make help          # Show all available commands
make install       # Install all dependencies (creates venv/)
make generate      # Generate resume outputs (HTML/JSON/PDF)
make test          # Run test suite
make dev           # Start development server
make build         # Build for production
make clean         # Remove generated files
make lint          # Lint code
```

### Testing

The project includes automated tests for:

- PDF rendering: print HTML, one-page fit, document metadata
- Public payload: contact privacy, email obfuscation, embedded labels
- Language discovery and YAML merge with the English base
- Schema validation of every language file

```bash
# Run all tests
make test

# Run a specific test file
pytest tests/test_pdf_generation.py -v
```

### Pre-commit Hooks

Pre-commit hooks are configured to:

- Validate resume YAML against the schema
- Format Python code (black, isort, flake8)
- Format JavaScript/React code (prettier)
- Lint Markdown files
- Check for TODO/FIXME comments

The generated `web/public/cv_<lang>.json` files are not touched by the hooks:
regenerate them yourself with `make generate` before committing data changes.

```bash
# Install pre-commit hooks
pre-commit install

# Run hooks manually
pre-commit run --all-files
```

### CI/CD

GitHub Actions automatically:

- Runs pre-commit checks on pull requests
- Installs the Chromium used for the PDFs
- Executes the test suite and `make generate`
- Builds and deploys `dist/` on pushes to `main`
- Validates resume data schema
- Ensures code quality standards

The workflow pins the current major of every Action it uses, listed in the
header of `.github/workflows/deploy.yml` with links to their releases. Build
the app with Node 24 there; the Node hooks inside `.pre-commit-config.yaml`
stay on the Node 22 line, for the reason documented in [FAQ.md](docs/FAQ.md).

## 🤝 Contributing

Contributions welcome! Open an issue or a pull request with a short description
of the layout or language you add.

### Areas for Contribution

- 🎨 **Templates** — Minimal, sidebar, creative layouts
- 🌍 **Translations** — Data files plus a labels block (see "Add a Language")
- 🐛 **Bug fixes** — Quality improvements
- 📝 **Documentation** — Guides, examples, tutorials
- ✨ **Features** — Propose them in an issue first

## 📊 Project Status

- **Version:** 1.0.0
- **Status:** Production-ready, actively maintained
- **License:** MIT
- **Last Updated:** December 2026

## 📋 License

MIT — See [LICENSE](LICENSE) for details.

Free to use, modify, and distribute.

## 🙌 Acknowledgments

Inspired by:

- Infrastructure-as-Code principles
- Version control best practices
- Modern DevOps workflows

## 💬 Questions?

- Open an [Issue](https://github.com/Esysc/resume-as-code/issues)
- Check [Documentation](docs/)
- See [FAQ](docs/FAQ.md)

---

**Made with ❤️ for developers who think infrastructure-first.**

⭐ If you find this useful, please star the repo!

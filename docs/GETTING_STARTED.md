# Getting Started with Resume as Code

This guide walks you through setting up your own Resume-as-Code instance.

## Prerequisites

- Python 3.12+
- Node.js 20+
- Git
- GitHub account
- A browser for the PDF rendering (installed by Playwright)

## Step 1: Fork or Clone

### Option A: Fork on GitHub (Recommended for a public resume)

1. Go to [resume-as-code](https://github.com/Esysc/resume-as-code)
2. Click **Fork**
3. Clone your fork:

   ```bash
   git clone https://github.com/YOUR_USERNAME/resume-as-code.git
   cd resume-as-code
   ```

### Option B: Clone

```bash
git clone https://github.com/YOUR_USERNAME/resume-as-code.git
cd resume-as-code
```

## Step 2: Setup Environment

### Backend

```bash
# Create virtual environment
python -m venv venv

# Activate it
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r backend/requirements.txt

# Chromium used to print the PDFs
playwright install chromium
```

### Frontend

```bash
cd web
npm install
cd ..
```

Or, once: `make install`.

## Step 3: Replace the Sample Data

The repository ships with placeholder data in `cv-data/cv_en.yml`. Edit it:

```yaml
personal:
  name: Your Name
  title: Senior Engineer
  headline: Senior Engineer | Cloud Platform
  location:
    city: Your City
    region: Your Country
  email: your.email@example.com
  phone: "+1 (555) 123-4567"

summary: >-
  Your professional profile here...

competency_groups:
  - id: comp_1
    title: Cloud & Platform
    items:
      - Kubernetes, Terraform, CI/CD pipelines.

experience:
  - id: exp_1
    company: Your Company
    location: Your City
    period: 2020 - Present
    title: Your Job Title
    highlights:
      - label: Infrastructure & quality
        text: One responsibility you own, with the teams involved.
    environment: Python, Kubernetes, AWS

education:
  - id: edu_1
    degree: Your Degree
    institution: Your Institution
    period: 2018 - 2020
```

See [CV_SCHEMA.md](CV_SCHEMA.md) for the complete field reference.

### Add Other Languages

`cv-data/cv_fr.yml` overrides only the translated fields; the UI labels live
in `backend/translations.yml`. README > "Add a Language" documents the whole
procedure for any additional language.

## Step 4: Generate Outputs

```bash
python backend/generate.py
```

For every language found in `cv-data/`:

- `dist/cv_en.html` — print-ready HTML
- `dist/cv_en.pdf` — PDF printed by a headless Chromium
- `dist/cv_en.json` — full payload (gitignored)
- `web/public/cv_en.json` — sanitized payload used by the web app

`make generate` does the same thing.

## Step 5: Preview Locally

```bash
# Development server on port 3000
cd web && npm run dev
```

Open <http://localhost:3000> in your browser. The page reads the generated
`web/public/cv_<lang>.json`, so run the generator first when you change data.

## Step 6: Deploy to GitHub Pages

### 1. Enable GitHub Pages

In your repository settings:

1. Go to **Settings** → **Pages**
2. Set **Source** to **GitHub Actions**
3. Save

### 2. Push to GitHub

```bash
git add .
git commit -m "Initial resume setup"
git push origin main
```

GitHub Actions will automatically:

1. Run the checks and tests
2. Generate HTML/JSON/PDF
3. Build the React app
4. Deploy `dist/` to GitHub Pages

### 3. View Your Resume

Your resume is live at: `https://YOUR_USERNAME.github.io/resume-as-code`

## Workflow: Updating Your Resume

### 1. Edit YAML

```bash
nano cv-data/cv_en.yml
```

### 2. Test Locally

```bash
make generate
cd web && npm run dev
```

### 3. Commit and Push

```bash
git add cv-data/cv_en.yml
git commit -m "Update: Added new project"
git push origin main
```

✅ Your resume is updated automatically!

## Creating Role-Specific PDFs (Local)

For targeted job applications, create a local branch:

```bash
# Branch for a specific role
git checkout -b feature/resume-manager

# Emphasise leadership and mentoring in cv_en.yml
nano cv-data/cv_en.yml

# Regenerate the PDF
make generate

# Send dist/cv_en.pdf to the recruiter, keep the branch local
git checkout main
git branch -d feature/resume-manager
```

`dist/` is gitignored, so the branch never reaches GitHub.

## Customization

### Change Colors

`web/src/styles/App.css` and `backend/templates/cv.html` use the same
variables:

```css
:root {
  --navy: #1e3a8a;    /* Headings, links, accents */
  --text: #374151;    /* Body text */
  --page: #eef2f7;    /* Page background */
  --card: #ffffff;    /* Content card */
}
```

### Change Fonts

```css
body {
  font-family: Helvetica, Arial, sans-serif;
}
```

Set the same rule in the `<style>` block of `backend/templates/cv.html` to
keep the PDF consistent.

### Change Layout

The layout lives in two places that mirror each other:

- `backend/templates/cv.html` — HTML and PDF
- `web/src/components/` + `web/src/styles/App.css` — web app

Change a section in both files to keep the print and the web identical.

## Troubleshooting

### "ModuleNotFoundError: No module named 'pydantic'"

```bash
pip install -r backend/requirements.txt
```

### "npm: command not found"

Install Node.js from <https://nodejs.org>

### "PDF generation failed" / "Executable doesn't exist"

The Chromium used to print the PDF is missing:

```bash
playwright install chromium
```

On Linux CI or servers, Playwright may also need system libraries:
`playwright install-deps chromium`.

### Changes not showing

1. Regenerate outputs: `make generate`
2. Reload the dev server, or rebuild: `cd web && npm run build`
3. Push to GitHub: `git push`
4. Wait ~30 seconds for GitHub Actions to finish

## Next Steps

- Read [CV_SCHEMA.md](CV_SCHEMA.md) for the data structure
- Check [ROADMAP.md](ROADMAP.md) for planned features
- See [FAQ.md](FAQ.md) for common questions

## Questions?

- Open an [Issue](https://github.com/Esysc/resume-as-code/issues)
- Check the [FAQ](FAQ.md)

---

Happy resume-ing! 🎉

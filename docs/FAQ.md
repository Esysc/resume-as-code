# Frequently Asked Questions

## General

**Q: Is Resume as Code free?**
A: Yes! It's MIT licensed and open source.

**Q: Can I use it privately?**
A: Yes. Keep the repository private — only the rendered resume is published.

**Q: Do I need to be a developer?**
A: Not necessarily. Edit YAML files and push to GitHub. No coding required.

**Q: How do I keep my resume updated?**
A: Edit `cv-data/cv_en.yml`, run `make generate` to check it locally, then
push. Changes deploy automatically.

## Setup

**Q: What if I get errors running `generate.py`?**
A: Ensure Python 3.12+ and the dependencies are installed, plus the browser
used to print the PDFs:

```bash
pip install -r backend/requirements.txt
playwright install chromium
```

**Q: Can I deploy somewhere other than GitHub Pages?**
A: Yes! The `dist/` folder is fully static — deploy it to Netlify, Vercel,
Cloudflare Pages or any static host.

**Q: How do I update the public site?**
A: Push to the `main` branch. GitHub Actions regenerates and deploys.

## Customization

**Q: How do I change colors?**
A: Edit the CSS variables (`--navy`, `--text`, `--page`, `--card`) in
`web/src/styles/App.css` and in the `<style>` block of
`backend/templates/cv.html`.

**Q: Can I use a custom domain?**
A: Yes. See the GitHub Pages documentation.

**Q: How do I add new sections?**
A: Add the field to `backend/parsers/schema.py`, fill it in
`cv-data/cv_en.yml`, then render it in `backend/templates/cv.html` (print/PDF)
and in a component under `web/src/components/` (web app).

## Multi-Language

**Q: How do I add a new language?**
A: Add `cv-data/cv_XX.yml` with the fields you want to translate, add a
matching block in `backend/translations.yml`, then add the language to
`AVAILABLE_LANGUAGES` in `web/src/utils/cv-data.js`. See README > "Add a
Language" for the details.

**Q: Do I need to maintain several separate CVs?**
A: No. Translation files only contain the fields you translate — the rest is
inherited from `cv_en.yml`, matched by the `id` of each list item.

**Q: Where do the section titles come from?**
A: `backend/translations.yml`. They are code, not data, so switching a fork
to your own language set is a one-file change.

## PDFs & Exports

**Q: How do I generate role-specific PDFs?**
A: Create a local Git branch, edit the YAML, run `make generate`, don't push.
See [GETTING_STARTED.md](GETTING_STARTED.md#creating-role-specific-pdfs-local).

**Q: Can I download the PDF?**
A: The build writes `dist/cv_en.pdf` (one file per language). The web page
also offers a "Download PDF" button that prints the page you are reading,
in your browser.

**Q: Can I add custom fonts to the PDF?**
A: The PDF is printed by a headless Chromium, so any CSS the browser
understands works: set `font-family` in `backend/templates/cv.html`, and
install the font in the environment rendering the PDF.

**Q: My PDF spills onto a second page**
A: The layout is sized to fit A4 in one page. Trim highlights or the
`environment` lines of the role that overflow, then run `make test` — it
asserts the sample data fits one page.

## Contributing

**Q: How do I contribute?**
A: See [CONTRIBUTING.md](../CONTRIBUTING.md).

**Q: What kind of contributions are needed?**
A: Templates, translations, documentation, features, bug fixes.

**Q: Can I create a template?**
A: Absolutely. `backend/templates/cv.html` is a Jinja2 template, and
`web/src/components/` mirrors it — contribute both, plus a note in the
README about the sections it renders.

## Troubleshooting

**Q: My site isn't updating on GitHub Pages**
A:

1. Check the GitHub Actions logs
2. Ensure your changes are pushed to `main`
3. Wait ~30 seconds and refresh the browser cache

**Q: "Module not found" errors**
A: Install the dependencies, in a virtualenv (system Python is externally
managed on macOS and Debian):

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r backend/requirements.txt
playwright install chromium
cd web && npm install
```

Or run `make install`, then the other targets pick up `venv/bin/` themselves.

**Q: "Executable doesn't exist" when generating the PDF**
A: Playwright's Chromium is missing: `playwright install chromium`.

**Q: The PDF looks different from the web page**
A: Both come from the same layout, so a difference means a CSS rule is
print-specific. Compare `web/src/styles/App.css` with the `<style>` block of
`backend/templates/cv.html`.

**Q: The pre-commit prettier hook fails with `npm error code EALLOWGIT`**
A: Do not raise the Node pin in `.pre-commit-config.yaml`. Its Node hook
environments need an npm that still installs `mirrors-prettier`'s placeholder
package from a git URL, which npm 11 (Node 23+) refuses. The app itself builds
on Node 24; the hooks stay on the Node 22 line.

**Q: Changes work locally but not on Pages**
A: Did you commit and push? GitHub Actions only runs on pushes.

## Best Practices

**Q: How often should I update my resume?**
A: Treat it like code — commit milestones, promotions, new competencies.

**Q: Should I make my repo public?**
A: The infrastructure is public, the data does not have to be: run the
pipeline in a private fork. The public JSON never carries your phone, and
the email is shipped obfuscated.

**Q: What if I change jobs?**
A: Edit `cv-data/cv_en.yml`:

1. Add the new experience entry
2. Close the previous role (`period` end date instead of "Present")
3. Update the summary and the headline
4. Push to GitHub

**Q: Can I use this for a portfolio instead of a CV?**
A: Yes. Fill `personal_projects`, keep the layout, and the Projects section
appears in the print/PDF and in the app automatically.

---

Still have questions? [Open an Issue](https://github.com/Esysc/resume-as-code/issues)!

# Contributing to Resume as Code

Thank you for your interest in contributing! We welcome all kinds of contributions:

- 🐛 **Bug reports** and fixes
- ✨ **New features** and improvements
- 📝 **Documentation** enhancements
- 🎨 **Templates** and themes
- 🌍 **Translations** to new languages
- 💡 **Ideas** and suggestions

## Code of Conduct

Please be respectful and constructive. We're building a welcoming community.

## Getting Started

### 1. Fork the Repository

```bash
git clone https://github.com/YOUR_FORK/resume-as-code.git
cd resume-as-code
```

### 2. Create a Feature Branch

```bash
git checkout -b feature/your-feature-name
```

Use clear branch names:

- `feature/new-template` — New template
- `fix/language-switch-bug` — Bug fix
- `docs/deployment-guide` — Documentation
- `i18n/spanish-translation` — Translation

### 3. Make Your Changes

Follow these guidelines:

#### Python (Backend)

```python
# Use type hints
def generate_html(cv_data: dict) -> str:
    """Generate HTML from CV data.

    Args:
        cv_data: Parsed CV data dictionary

    Returns:
        HTML string
    """
    # Implementation
    return html
```

#### JavaScript/React (Frontend)

```javascript
// Components take a props object and return markup
export default function Skills({ skills, groups, title }) {
  return (
    <section id="skills" className="section">
      <h2 className="section-title">{title}</h2>
      {/* ... */}
    </section>
  );
}
```

#### Labels and Layout

- UI labels belong to `backend/translations.yml`, one block per language,
  never to the resume data.
- The print template (`backend/templates/cv.html`) and the web components
  (`web/src/components/`) mirror each other: when a section changes, change
  both, and update `web/src/styles/App.css` accordingly.
- Resume data belongs in `cv-data/cv_<language>.yml` and must be validated
  by `backend/parsers/schema.py`.

#### Documentation

- Use clear, concise language
- Include code examples
- Add table of contents for long docs
- Keep lines under 100 characters where possible

### 4. Test Your Changes

```bash
# Backend tests (from the repository root)
make test

# Frontend checks
cd web
npm run lint
npm run format

# Manual testing
make generate
cd web && npm run dev
```

### 5. Commit Messages

Write clear commit messages:

```bash
git commit -m "feat: add support for certifications section"
git commit -m "fix: language selector not persisting to localStorage"
git commit -m "docs: add customization guide"
git commit -m "refactor: simplify HTML generator"
```

Use conventional commits:

- `feat:` — New feature
- `fix:` — Bug fix
- `docs:` — Documentation
- `refactor:` — Code improvement
- `test:` — Test additions
- `style:` — Formatting changes

### 6. Push and Create a Pull Request

```bash
git push origin feature/your-feature-name
```

Then open a PR on GitHub with:

- Clear title
- Description of changes
- Motivation/context
- Screenshots (if UI changes)
- Checklist of testing

## PR Checklist

Before submitting, ensure:

- [ ] Code follows project style
- [ ] Tests pass (`make test` + `pre-commit run --all-files`)
- [ ] Documentation is updated
- [ ] No breaking changes (or clear migration guide)
- [ ] Commit messages are clear
- [ ] Changes are focused on one feature/fix

## Development Setup

### Backend

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r backend/requirements.txt
pip install pytest pylint pre-commit

# Browser used to print the PDFs
playwright install chromium
```

### Frontend

```bash
cd web
nvm use 24  # the version used by CI and the pre-commit hooks
npm install
npm run dev
```

### Running Tests

```bash
# Full backend test suite (from the repository root)
make test

# A single test file
pytest tests/test_pdf_generation.py -v

# Frontend checks
cd web && npm run lint
```

## Areas We Need Help With

### 🎨 Templates

Add new resume templates (e.g., `minimal`, `sidebar`, `creative`):

```text
backend/templates/
├── cv.html              # Current (modern)
├── cv_minimal.html      # New template
├── cv_sidebar.html      # New template
└── cv_creative.html     # New template
```

### 🌍 Translations

Add translations for new languages:

```yaml
# cv-data/cv_es.yml - only the translated fields
summary: >-
  Kurzprofil in Spanish, two or three lines.

experience:
  - id: exp_1
    title: Engineer Senior de la Plateforme
```

Also add a `es:` block to `backend/translations.yml` with the UI labels, and
register the language in `AVAILABLE_LANGUAGES` in `web/src/utils/cv-data.js`.
The schema itself does not change per language: see README > "Add a
Language".

### 📝 Documentation

- Deployment guides (Netlify, Vercel, AWS)
- Tutorial videos
- Use case examples
- Advanced customization

### 🐛 Known Issues

See [Issues](https://github.com/Esysc/resume-as-code/issues)
for bugs we're aware of.

## Questions?

- Comment on related issues
- Open a discussion
- Email maintainers

## License

By contributing, you agree your code will be licensed under MIT License.

---

**Thank you for making CV as Code better!** 🎉

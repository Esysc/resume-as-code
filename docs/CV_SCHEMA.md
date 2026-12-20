# CV Data Schema

Complete documentation of the YAML resume data structure
(`cv-data/cv_<language>.yml`), validated by `backend/parsers/schema.py`.

## Structure Overview

Types are placeholders; the complete, valid examples are further down.

```text
personal:
  name: string
  title: string
  headline: string (optional)
  location:
    city: string
    region: string (optional)
  email: string (optional)
  phone: string (optional)
  linkedin: string (optional)
  github: string (optional)

summary: string

competency_groups:
  - id: string
    title: string
    items: [string]

experience:
  - id: string
    title: string
    company: string
    location: string
    period: string
    highlights: [{ label: string (optional), text: string }]
    environment: string (optional)
    description: string (optional)

education:
  - id: string
    degree: string
    institution: string
    location: string (optional)
    period: string (optional)
    description: string (optional)

skills: [string]

personal_projects:
  - id: string
    repository: string (optional)
    date: string (optional)
    name: string
    description: string

languages:
  - id: string
    language: string
    level: string

certifications:
  - id: string
    name: string
    issuer: string (optional)
    date: string (optional)

continuous_training:
  - id: string
    name: string
    issuer: string (optional)
    date: string (optional)
```

Only `personal`, `summary` and the marked fields are required; every list
defaults to empty, so a section disappears from the layout when it is not
filled in.

## Detailed Sections

### Personal

Rendered as the header of the page and of the PDF: name and headline on the
left, location and links on the right.

```yaml
personal:
  name: John Doe                       # Full name (required)
  title: Senior Engineer               # Role (required)
  headline: Senior Engineer | Cloud Platform & Technical Coordination
  location:
    city: Your City                  # Shown as "city, region"
    region: Your Country
  email: john.doe@example.com        # Used by the contact flow
  phone: "+41 00 000 00 00"          # Print only, never published as JSON
  linkedin: https://www.linkedin.com/in/your-profile
  github: https://github.com/your-username
```

`headline` is what appears under the name; when it is omitted, `title` is
used instead. The links are printed without their protocol prefix.

### Summary

A short professional profile, two or three lines, shown in the profile panel:

```yaml
summary: >-
  Two or three lines about your role, your technical domain and the
  kind of responsibility you hold.
```

Use `>-` (or `>`) for multi-line text.

### Competency Groups

The main skills block: one row per group, label on the left, prose on the
right.

```yaml
competency_groups:
  - id: comp_1
    title: Cloud & Platform
    items:
      - Containerisation (Kubernetes, Docker), Infrastructure-as-Code
        (Terraform, Ansible), CI/CD and GitOps pipelines.

  - id: comp_2
    title: Quality & Observability
    items:
      - End-to-end validation, automated testing, metric dashboards.
```

`items` are free-form paragraphs: one item per paragraph. When
`competency_groups` is empty, the flat `skills` list is rendered instead.

### Skills (flat fallback)

```yaml
skills:
  - Cloud & Platform
  - CI/CD & GitOps
  - Secure secrets management
```

### Experience

```yaml
experience:
  - id: exp_1                        # Merge key across language files
    company: Example Cloud SA        # Company name (required)
    location: Your City              # City (required)
    period: Since January 2025       # Displayed on the right of the title
    title: Senior Platform Engineer  # Role (required)
    highlights:
      - label: Infrastructure & quality
        text: One responsibility you own, with the teams involved and
          the standard you set.
      - label: Observability
        text: One measurable outcome, with the tooling used.
    environment: Kubernetes, Python, Grafana, Prometheus, AWS, GitOps
```

**Tips:**

- The `label` is rendered in bold, followed by the sentence: it lets a
  recruiter scan the roles in a few seconds.
- Keep 2 to 4 highlights per role, each one about a single responsibility.
- `environment` lists the stack of that role; it prints under the highlights
  in a smaller type.
- `description` is available when you prefer one paragraph to bullets.

### Education

```yaml
education:
  - id: edu_1
    degree: Sample Degree            # Shown in bold
    institution: Example Institution # Shown in italic, with location/period
    location: Your City
    period: 2006 - 2007
    description: Field and duration of the studies.
```

### Certifications and Continuous Training

```yaml
certifications:
  - id: cert_1
    name: Sample Certification
    issuer: Example Issuer
    date: Issued in 2023

continuous_training:
  - id: train_1
    name: Sample Course
    issuer: Example Issuer
    date: '2023'
```

Both are rendered inside the Education & Certifications section;
`continuous_training` is grouped under one label.

### Languages

```yaml
languages:
  - id: lang_en
    language: English
    level: C2
```

Use the CEFR levels (`A1` to `C2`) or a word such as `Native`.

### Personal Projects

```yaml
personal_projects:
  - id: proj_1
    repository: https://github.com/your-username/your-project
    date: '2025'
    name: Your Project
    description: What the project does and who uses it.
```

The name becomes a link when `repository` is set. This section is rendered
only when the list is not empty.

## Validation Rules

| Field | Rule |
| --- | --- |
| `personal.name`, `.title`, `.location.city` | Required, not empty |
| `personal.email` | Valid address (`pydantic[email]`) |
| `summary` | Required string |
| `experience[].title/company/location/period` | Required strings |
| `experience[].highlights[].text` | Required, `label` optional |
| `competency_groups[].id`, `personal_projects[].id` | Required, unique |
| Everything else | Optional, list defaults to empty |

Unknown keys are kept, so a custom template can read its own fields.

Run the validation locally:

```bash
python hooks/validate_cv.py
```

It validates every `cv-data/cv_*.yml` file, after merging it with the English
base, exactly as the pre-commit hook does.

## Examples

### Example 1: Senior Engineer

```yaml
personal:
  name: John Doe
  title: Senior Engineer
  headline: Senior Engineer | Cloud Platform
  location:
    city: Your City
    region: Your Country
  email: john.doe@example.com

summary: >-
  Senior engineer owning the platform of a mid-size company: deployment
  pipelines, observability and the quality gates in front of every release.

competency_groups:
  - id: comp_1
    title: Cloud & Platform
    items:
      - Kubernetes, Terraform, GitOps pipelines.

experience:
  - id: exp_1
    company: Example Cloud SA
    location: Your City
    period: Since January 2025
    title: Senior Platform Engineer
    highlights:
      - label: Infrastructure & quality
        text: Owns the deployment pipeline and the release gates.
    environment: Kubernetes, Python, GitLab, GitOps

skills:
  - Cloud & Platform
  - CI/CD & GitOps
```

### Example 2: Recent Graduate

```yaml
personal:
  name: John Doe
  title: Junior Engineer
  headline: Junior Engineer | Data
  location:
    city: Your City
    region: Your Country
  email: john.doe@example.com

summary: >-
  Recent graduate, currently building the first data projects of a
  personal portfolio.

education:
  - id: edu_1
    degree: Sample Degree
    institution: Example Institution
    period: 2022 - 2025
    description: Completed the supervised practice project.

personal_projects:
  - id: proj_1
    repository: https://github.com/your-username/your-project
    date: '2025'
    name: Your Project
    description: A small tool that validates a dataset before a model runs.

languages:
  - id: lang_en
    language: English
    level: C2
```

## Multi-Language

Each language is one file, `cv_<language>.yml`, merged on top of the English
base. Lists are merged by `id`, so only the translated fields of a list item
have to be repeated:

```yaml
# cv-data/cv_fr.yml
summary: >-
  Senior engineer owning the platform of a mid-size company.

experience:
  - id: exp_1
    title: Engineer Senior de la Plateforme
    # company, period, environment, id inherited from cv_en.yml
```

See README > "Add a Language" for the full procedure, and
[translations.yml](../backend/translations.yml) for the UI labels of each
language.

## Tips & Best Practices

- **Write for a recruiter first** — name, headline and profile must answer
  "what does this person do?" in one glance.
- **One responsibility per highlight** — a label plus one sentence.
- **Keep dates as displayed text** — `Since January 2025` prints as is;
  the schema does not parse them.
- **Never store secrets or private addresses** — the public JSON is
  sanitized, but the Git history keeps everything.
- **Keep IDs stable** — they are the merge key and the anchor for translations.
- **One commit per meaningful change** — the Git history becomes the
  history of your career.

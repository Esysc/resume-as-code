"""
Tests for the PDF pipeline (print HTML + headless browser rendering).
"""

import tempfile
from pathlib import Path

from pypdf import PdfReader

from backend.generators.html_generator import generate_html
from backend.generators.pdf_generator import generate_pdf
from backend.parsers.schema import validate_cv
from backend.parsers.yaml_parser import load_translations, parse_cv_with_base

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CV_DATA_DIR = PROJECT_ROOT / "cv-data"

# Section titles the print template renders as a heading
RENDERED_SECTIONS = (
    "competency_groups",
    "skills",
    "experiences",
    "education_certifications",
    "recent_projects",
    "languages",
    "certifications",
    "continuous_training",
)


def _cv_data(language: str):
    """Validated CV data of one sample language."""
    return validate_cv(
        parse_cv_with_base(str(CV_DATA_DIR / f"cv_{language}.yml"))
    ).model_dump()


def test_available_languages():
    """Sample data ships one file per language, English first."""
    languages = sorted(
        path.stem.split("_")[1]
        for path in CV_DATA_DIR.glob("cv_*.yml")
        if "_" in path.stem
    )
    assert languages == ["en", "fr"], f"Unexpected languages: {languages}"


def test_print_html_renders_every_language():
    """The print template renders for every language without leftovers."""
    for language in ("en", "fr"):
        cv_data = _cv_data(language)
        html = generate_html(cv_data, language)
        labels = load_translations()[language]["sections"]

        assert "<!DOCTYPE html>" in html
        assert cv_data["personal"]["name"] in html
        assert cv_data["summary"] in html
        for key in RENDERED_SECTIONS:
            assert labels[key] in html, f"missing section: {labels[key]}"
        # nothing left unrendered
        assert "{{" not in html
        assert "{%" not in html
        print(f"\u2132 print HTML ok for {language.upper()}")


def test_pdf_metadata_and_layout():
    """Generated PDFs carry document metadata and fit on one page."""
    for language in ("en", "fr"):
        cv_data = _cv_data(language)

        with tempfile.TemporaryDirectory() as tmpdir:
            pdf_path = Path(tmpdir) / f"cv_{language}.pdf"
            # the renderer prints the sibling HTML file of the PDF
            (Path(tmpdir) / f"cv_{language}.html").write_text(
                generate_html(cv_data, language), encoding="utf-8"
            )
            generate_pdf(cv_data, str(pdf_path), language)

            assert pdf_path.exists(), f"No PDF generated for {language}"
            assert pdf_path.stat().st_size > 1000, "PDF looks empty"

            reader = PdfReader(str(pdf_path))
            meta = reader.metadata
            assert meta.title == f'{cv_data["personal"]["name"]} - {cv_data["personal"]["headline"]}'
            assert meta.author == cv_data["personal"]["name"]
            assert meta.creator == "Resume-as-Code"
            assert meta.producer.startswith("Resume-as-Code")
            assert meta.subject
            assert len(reader.pages) == 1, f"{language} PDF does not fit one page"
        print(f"\u2132 PDF metadata ok for {language.upper()}")


def test_print_html_uses_language_labels():
    """The French print layout uses French labels, not the English ones."""
    cv_data = _cv_data("fr")
    html = generate_html(cv_data, "fr")

    assert "Experience professionnelle" in html
    assert "Work Experience" not in html


if __name__ == "__main__":
    test_available_languages()
    test_print_html_renders_every_language()
    test_pdf_metadata_and_layout()
    print_html_uses_language_labels()
    print("\u276f All PDF tests passed!")

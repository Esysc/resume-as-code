"""
What the public JSON exposes (and what it must never expose).
"""

import base64
import json
import re
from pathlib import Path

from backend.generators.html_generator import generate_html
from backend.generators.json_generator import generate_json, generate_public_json
from backend.parsers.schema import validate_cv
from backend.parsers.yaml_parser import load_translations, parse_cv_with_base

CV_DATA_DIR = Path(__file__).resolve().parent.parent / "cv-data"


def _cv_data(language: str):
    return validate_cv(
        parse_cv_with_base(str(CV_DATA_DIR / f"cv_{language}.yml"))
    ).model_dump()


def _decoded_email(obfuscated: str) -> str:
    """Reverse of the backend obfuscation: split@reverse->encode->reverse."""
    user, domain = obfuscated.split("@")
    decode = lambda part: base64.b64decode(part[::-1])[::-1].decode("utf-8")
    return f"{decode(user)}@{decode(domain)}"


def test_public_json_hides_direct_contacts():
    """Phone never reaches the public JSON."""
    for language in ("en", "fr"):
        public = json.loads(generate_public_json(_cv_data(language), language))

        assert "phone" not in public["personal"], "phone leaked in the JSON"
        assert "email" in public["personal"], "contact flow needs the email"
        print(f"\u2132 contact privacy ok for {language.upper()}")


def test_public_json_email_is_obfuscated():
    """The email ships obfuscated and still resolves to the real address."""
    cv_data = _cv_data("en")
    public = json.loads(generate_public_json(cv_data, "en"))
    obfuscated = public["personal"]["email"]

    assert obfuscated != cv_data["personal"]["email"]
    assert "@" in obfuscated
    assert _decoded_email(obfuscated) == cv_data["personal"]["email"]


def test_public_json_carries_ui_labels():
    """Labels come from backend/translations.yml, so the viewer needs no copy."""
    translations = load_translations()
    for language in ("en", "fr"):
        ui = json.loads(generate_public_json(_cv_data(language), language))["ui"]

        assert ui["experience"] == translations[language]["sections"]["experiences"]
        assert ui["downloadPDF"] == translations[language]["fields"]["download_pdf"]
        assert ui["contactTitle"] == translations[language]["contact"]["contact_title"]
        assert translations[language] and ui, "labels must not be empty"


def test_private_html_keeps_full_contact():
    """The generated HTML/PDF keeps the plain contact details."""
    cv_data = _cv_data("en")
    html = generate_html(cv_data, "en")

    assert cv_data["personal"]["phone"] in html
    assert cv_data["personal"]["email"] in html
    # section markers used by the print layout / PDF export
    markers = set(re.findall(r'data-section="([^"]+)"', html))
    assert {
        "competency-groups",
        "experiences",
        "education-certifications",
        "languages",
        "projects",
    } <= markers


def test_private_json_keeps_full_contact():
    """The dist/ payload is the full one, unlike the public payload."""
    cv_data = _cv_data("en")
    full = json.loads(generate_json(cv_data, "en"))

    assert full["personal"]["phone"] == cv_data["personal"]["phone"]
    assert full["personal"]["email"] == cv_data["personal"]["email"]


if __name__ == "__main__":
    test_public_json_hides_direct_contacts()
    test_public_json_email_is_obfuscated()
    test_public_json_carries_ui_labels()
    test_private_html_keeps_full_contact()
    test_private_json_keeps_full_contact()
    print("\u276f All privacy tests passed!")

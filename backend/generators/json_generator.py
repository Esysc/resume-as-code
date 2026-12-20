"""JSON generation from CV data.

Includes helpers to produce sanitized public JSON by removing PII
and obfuscating email with base64 encoding.
"""

import base64
import json
from copy import deepcopy
from typing import Any, Dict

from backend.parsers.yaml_parser import load_translations

PII_FIELDS = {"phone", "birth_date"}

# English fallbacks, used when a language block omits a label
CERTIFICATIONS_LABEL = "Education & Certifications"
STATUS_LABEL = "Please fill in your name and your message."


def _ui_labels(language: str) -> Dict[str, str]:
    """Build the flat ``ui`` label map the React components read.

    Args:
        language: Language code (en, fr, ...)

    Returns:
        Dictionary with UI labels keyed by component-friendly names
    """
    translations = load_translations()
    lang_translations = translations.get(language, translations.get("en", {}))
    sections = lang_translations.get("sections", {})
    fields = lang_translations.get("fields", {})
    contact = lang_translations.get("contact", {})

    return {
        "summary": sections.get("summary", "Summary"),
        "competencies": sections.get("competency_groups", "Skills & Competencies"),
        "experience": sections.get("experiences", "Work Experience"),
        "education": sections.get("education", "Education"),
        "educationCertifications": sections.get(
            "education_certifications",
            CERTIFICATIONS_LABEL,
        ),
        "skills": sections.get("skills", "Skills"),
        "projects": sections.get("projects", "Projects"),
        "recentProjects": sections.get("recent_projects", "Recent Projects"),
        "languages": sections.get("languages", "Languages"),
        "certifications": sections.get("certifications", "Certifications"),
        "training": sections.get("continuous_training", "Continuous Training"),
        "environment": fields.get("environment", "Environment"),
        "selectLanguage": fields.get("select_language", "Select language"),
        "downloadPDF": fields.get("download_pdf", "Download PDF"),
        "contact": contact.get("contact", "Contact"),
        "contactTitle": contact.get("contact_title", "Contact"),
        "contactIntro": contact.get("contact_intro", "Fill in this form to get in touch."),
        "nameLabel": contact.get("name_label", "Your name"),
        "emailLabel": contact.get("email_label", "Your email"),
        "messageLabel": contact.get("message_label", "Message"),
        "sendLabel": contact.get("send_label", "Send"),
        "mailtoHint": contact.get(
            "mailto_hint",
            "Opening your email app. If nothing happens, copy/paste the address.",
        ),
        "requiredStatus": contact.get("required_status", STATUS_LABEL),
    }


def _obfuscate_email(email: str) -> str:
    """Obfuscate an email so it is not directly scrapable.

    The scheme is split@reverse->encode->reverse: each half of the address
    is reversed, base64 encoded, then the encoded string is reversed again.
    """
    user, domain = email.split("@")
    user_encoded = base64.b64encode(user[::-1].encode("utf-8")).decode("utf-8")
    domain_encoded = base64.b64encode(domain[::-1].encode("utf-8")).decode("utf-8")
    return f"{user_encoded[::-1]}@{domain_encoded[::-1]}"


def _sanitize_public(data: Dict[str, Any]) -> Dict[str, Any]:
    """Return a sanitized copy of CV data for public use.

    Removes phone and birth_date from the personal section and obfuscates
    the email, which the frontend decodes on demand for the contact form.
    """
    sanitized = deepcopy(data)
    personal = dict(sanitized.get("personal", {}))

    for key in PII_FIELDS:
        personal.pop(key, None)

    if personal.get("email"):
        personal["email"] = _obfuscate_email(str(personal["email"]))

    sanitized["personal"] = personal
    return sanitized


def generate_json(cv_data: Dict[str, Any], language: str = "en") -> str:
    """Generate JSON from CV data.

    Args:
        cv_data: Parsed CV data (dict)
        language: Language code (en, fr, ...)

    Returns:
        JSON string with trailing newline
    """
    payload = {"language": language, "ui": _ui_labels(language), **cv_data}
    return json.dumps(payload, ensure_ascii=False, indent=2, default=str) + "\n"


def generate_public_json(cv_data: Dict[str, Any], language: str = "en") -> str:
    """Generate sanitized public JSON without PII and obfuscated email.

    Args:
        cv_data: Parsed and validated CV data (dict)
        language: Language code (en, fr, ...)

    Returns:
        JSON string with trailing newline
    """
    payload = {
        "language": language,
        "ui": _ui_labels(language),
        **_sanitize_public(cv_data),
    }
    return json.dumps(payload, ensure_ascii=False, indent=2, default=str) + "\n"

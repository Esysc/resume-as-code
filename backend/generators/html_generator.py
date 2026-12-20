"""HTML generation from CV data using the Jinja2 layout template."""

from pathlib import Path
from typing import Any, Dict

from jinja2 import Environment, FileSystemLoader

from backend.parsers.yaml_parser import load_translations

TEMPLATE_NAME = "cv.html"


def _short_url(value: str) -> str:
    """Trim the protocol and the trailing slash of a profile URL."""
    text = str(value)
    for prefix in ("https://www.", "https://"):
        text = text.replace(prefix, "")
    return text.rstrip("/")


def generate_html(cv_data: Dict[str, Any], language: str = "en") -> str:
    """Generate HTML from CV data.

    Args:
        cv_data: Parsed CV data
        language: Language code (en, fr, ...)

    Returns:
        HTML string
    """
    template_dir = Path(__file__).resolve().parent.parent / "templates"
    env = Environment(loader=FileSystemLoader(str(template_dir)), auto_reload=True, cache_size=0)
    env.filters["short_url"] = _short_url

    translations = load_translations()
    lang_translations = translations.get(language, translations.get("en", {}))

    template = env.get_template(TEMPLATE_NAME)

    return template.render(cv=cv_data, language=language, t=lang_translations)

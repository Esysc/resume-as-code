"""Main resume generation script.

Parses YAML CV data and generates HTML, JSON, and PDF outputs.

Every step below catches broadly on purpose: a language that fails to parse,
or one output format that fails to render, must not abort the other languages
and formats. The failure is reported and the loop continues.
"""

# pylint: disable=broad-exception-caught

import sys
from pathlib import Path

# Make the repository root importable: this script is run directly.
# pylint: disable=wrong-import-position
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from backend.generators.html_generator import generate_html  # noqa: E402
from backend.generators.json_generator import generate_json, generate_public_json  # noqa: E402
from backend.generators.pdf_generator import generate_pdf  # noqa: E402
from backend.parsers.schema import validate_cv  # noqa: E402
from backend.parsers.yaml_parser import get_language_from_filename, parse_cv_with_base  # noqa: E402


def main():
    """Generate resume outputs from YAML sources."""

    # Paths
    cv_data_dir = Path(__file__).parent.parent / "cv-data"
    dist_dir = Path(__file__).parent.parent / "dist"
    dist_dir.mkdir(exist_ok=True)
    web_public_dir = Path(__file__).parent.parent / "web" / "public"
    web_public_dir.mkdir(exist_ok=True)

    # English is the base file; other languages override it (cv_xx.yml).
    cv_files = sorted(cv_data_dir.glob("cv_*.yml"))
    if not cv_files:
        print("⚠️  No cv-data/cv_*.yml file found, nothing to generate")
        return

    print("🔄 Resume-as-Code Generator")
    print("=" * 50)

    for cv_file in cv_files:
        lang = cv_file.stem.removeprefix("cv_")

        print(f"\n📝 Processing: {lang.upper()}")

        # Parse YAML (with English as base for non-English languages)
        try:
            cv_data = parse_cv_with_base(str(cv_file))
            print("  ✓ Parsed YAML")
        except Exception as e:
            print(f"  ✗ Failed to parse: {e}")
            continue

        # Validate schema
        try:
            cv_data = validate_cv(cv_data).model_dump()
            print("  ✓ Validated schema")
        except Exception as e:
            print(f"  ✗ Validation failed: {e}")
            continue

        # Generate HTML (print layout, also rendered into the PDF)
        html_file = dist_dir / f"cv_{lang}.html"
        try:
            html_file.write_text(generate_html(cv_data, lang))
            print(f"  ✓ Generated HTML → {html_file.name}")
        except Exception as e:
            print(f"  ✗ HTML generation failed: {e}")

        # Generate JSON
        try:
            json_file = dist_dir / f"cv_{lang}.json"
            json_file.write_text(generate_json(cv_data, lang))
            # Sanitized JSON for web/public (no phone/DOB, obfuscated email)
            web_json_file = web_public_dir / f"cv_{lang}.json"
            web_json_file.write_text(generate_public_json(cv_data, lang))
            print(f"  ✓ Generated JSON → {json_file.name}")
        except Exception as e:
            print(f"  ✗ JSON generation failed: {e}")

        # Generate PDF (Playwright renders the HTML generated above)
        try:
            pdf_file = dist_dir / f"cv_{lang}.pdf"
            generate_pdf(cv_data, str(pdf_file), get_language_from_filename(str(cv_file)))
            print(f"  ✓ Generated PDF → {pdf_file.name}")
        except Exception as e:
            print(f"  ✗ PDF generation failed: {e}")

    print("\n" + "=" * 50)
    print("✅ Generation complete!")
    print(f"📁 Outputs: {dist_dir}")


if __name__ == "__main__":
    main()

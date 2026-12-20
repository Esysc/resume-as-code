"""
PDF generator for CV data using Playwright (browser-based)
Provides accurate CSS pagination support unlike WeasyPrint.
Adds document metadata (/Author, /Title, ...) to the rendered PDF.
"""

import asyncio
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict

from playwright.async_api import async_playwright
from pypdf import PdfReader, PdfWriter


async def _generate_pdf_async(html_path: str, output_path: str):
    """Generate PDF using Playwright (async)."""
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        html_file_url = f"file://{Path(html_path).absolute()}"
        await page.goto(html_file_url, wait_until="networkidle")
        await page.emulate_media(media="print")

        # The template declares @page { size: A4; margin: 0 } and handles
        # its own margins, so the output keeps exact A4 dimensions.
        await page.pdf(
            path=output_path,
            print_background=True,
            prefer_css_page_size=True,
        )

        await browser.close()


def _pdf_date() -> str:
    """Return a PDF date string in UTC (D:YYYYMMDDHHMMSSZ00'00')."""
    return datetime.now(timezone.utc).strftime("D:%Y%m%d%H%M%SZ00'00'")


def _subject(summary: str, limit: int = 220) -> str:
    """Use complete leading sentences for /Subject instead of a hard cut."""
    text = " ".join(summary.split())
    sentences = text.split(". ")
    result = ""
    for sentence in sentences:
        candidate = f"{result}. {sentence}" if result else sentence
        if result and len(candidate) > limit:
            break
        result = candidate
        if len(result) >= limit:
            break
    if len(result) < limit and len(sentences) > 1 and not result.endswith("."):
        result += "."
    if len(result) > limit:
        result = result[:limit].rsplit(" ", 1)[0] + "..."
    return result


def _keywords(cv_data: Dict[str, Any]) -> str:
    """Competency group titles and skills, de-duplicated, as PDF keywords."""
    keywords = []
    for group in cv_data.get("competency_groups", []):
        group_title = group.get("title")
        if group_title and group_title not in keywords:
            keywords.append(group_title)
    for skill in cv_data.get("skills", []):
        if skill not in keywords:
            keywords.append(skill)
    return ", ".join(keywords)


def _apply_metadata(cv_data: Dict[str, Any], output_path: str) -> None:
    """Post-process the generated PDF to add consistent document metadata."""
    personal = cv_data.get("personal", {})
    name = personal.get("name", "Resume")
    headline = personal.get("headline") or personal.get("title", "")
    summary = " ".join(str(cv_data.get("summary", "")).split())

    metadata = {
        "/Title": " - ".join(part for part in (name, headline) if part),
        "/Author": name,
        "/Subject": _subject(summary),
        "/Keywords": _keywords(cv_data),
        "/Creator": "Resume-as-Code",
        "/Producer": "Resume-as-Code (Playwright/Chromium)",
        "/CreationDate": _pdf_date(),
        "/ModDate": _pdf_date(),
    }

    reader = PdfReader(output_path)
    writer = PdfWriter()
    writer.append(reader)
    writer.add_metadata(metadata)

    temp_path = Path(output_path).with_suffix(".metadata.pdf")
    with temp_path.open("wb") as output_file:
        writer.write(output_file)
    temp_path.replace(output_path)


def generate_pdf(
    cv_data: Dict[str, Any],
    output_path: str,
    language: str = "en",
):
    """
    Generate PDF file from CV data using Playwright (browser-based)

    Args:
        cv_data: CV data dictionary (used for PDF metadata)
        output_path: Path where PDF file should be saved
        language: Language code (en, fr, etc.)
    """
    html_path = Path(output_path).with_suffix(".html")

    if not html_path.exists():
        message = f"❌ HTML file not found: {html_path}"
        print(message)
        raise FileNotFoundError(message)

    try:
        asyncio.run(_generate_pdf_async(str(html_path), output_path))
        _apply_metadata(cv_data, output_path)
        print(f"✓ Generated PDF: {output_path} ({language.upper()}, via Playwright/Chromium)")
    except Exception as e:
        print(f"❌ PDF generation failed: {e}")
        print("💡 Ensure Playwright browsers are installed:")
        print("   playwright install chromium")
        raise

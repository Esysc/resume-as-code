"""YAML parser for CV data and UI translations."""

from copy import deepcopy
from pathlib import Path
from typing import Any, Dict, List

import yaml


def parse_cv_file(filepath: str) -> Dict[str, Any]:
    """Parse CV YAML file.

    Args:
        filepath: Path to YAML file

    Returns:
        Parsed CV data dictionary
    """
    with open(filepath, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return data or {}


def deep_merge(base: Dict[str, Any], override: Dict[str, Any]) -> Dict[str, Any]:
    """Deep merge override into base dict.

    Lists are merged by matching 'id' field if present.

    Args:
        base: Base dictionary
        override: Override dictionary

    Returns:
        Merged dictionary
    """
    result = deepcopy(base)

    for key, value in override.items():
        if key in result:
            if isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = deep_merge(result[key], value)
            elif isinstance(result[key], list) and isinstance(value, list):
                # Merge lists by matching 'id' field
                result[key] = merge_lists_by_id(result[key], value)
            else:
                result[key] = value
        else:
            result[key] = value

    return result


def merge_lists_by_id(base_list: List[Any], override_list: List[Any]) -> List[Any]:
    """Merge two lists by matching 'id' field.

    Args:
        base_list: Base list
        override_list: Override list

    Returns:
        Merged list
    """
    # Create lookup by id for base items
    base_by_id = {}
    for item in base_list:
        if isinstance(item, dict) and "id" in item:
            base_by_id[item["id"]] = item

    result = []
    for item in base_list:
        if isinstance(item, dict) and "id" in item:
            item_id = item["id"]
            # Find matching override
            override_item = next(
                (o for o in override_list if isinstance(o, dict) and o.get("id") == item_id),
                None,
            )
            if override_item:
                result.append(deep_merge(item, override_item))
            else:
                result.append(item)
        else:
            result.append(item)

    # Append items that only exist in the override list
    for override_item in override_list:
        if isinstance(override_item, dict) and override_item.get("id") not in base_by_id:
            result.append(deepcopy(override_item))

    return result


def parse_cv_with_base(filepath: str, base_lang: str = "en") -> Dict[str, Any]:
    """Parse CV file with English as base and merge overrides.

    Args:
        filepath: Path to language-specific CV file
        base_lang: Base language code (default: en)

    Returns:
        Merged CV data dictionary
    """
    path = Path(filepath)
    lang = get_language_from_filename(filepath)

    # If it's the base language, just return it
    if lang == base_lang:
        return parse_cv_file(filepath)

    # Load base (English) file
    base_file = path.parent / f"cv_{base_lang}.yml"
    base_data = parse_cv_file(str(base_file))

    # Load language override
    override_data = parse_cv_file(filepath)

    # Merge
    return deep_merge(base_data, override_data)


def get_language_from_filename(filepath: str) -> str:
    """Extract the language code from a CV filename (cv_en.yml -> "en").

    Args:
        filepath: Path to the YAML file

    Returns:
        Language code (defaults to "en")
    """
    stem = Path(filepath).stem

    if "_" in stem:
        return stem.split("_")[-1]

    return "en"


def load_translations(translations_file: str = None) -> Dict[str, Dict[str, Any]]:
    """Load UI translation strings from backend/translations.yml.

    Args:
        translations_file: Optional path to a translations file

    Returns:
        Dictionary with structure: {language: {"sections": {...}, "fields": {...}}}
    """
    if translations_file is None:
        translations_file = str(Path(__file__).resolve().parent.parent / "translations.yml")

    path = Path(translations_file)

    if not path.exists():
        raise FileNotFoundError(f"Translations file not found: {translations_file}")

    with open(path, "r", encoding="utf-8") as f:
        try:
            translations = yaml.safe_load(f) or {}
        except yaml.YAMLError as e:
            raise ValueError(f"Error parsing translations file: {e}") from e

    return translations

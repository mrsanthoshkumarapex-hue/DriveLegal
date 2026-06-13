import json
import os
import re

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_PATH = os.path.join(BASE_DIR, "data")


def _strip_html_tags(text: str) -> str:
    if not isinstance(text, str):
        return text
    # Remove any HTML tags and collapse whitespace
    cleaned = re.sub(r"<[^>]+>", "", text)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned


def get_rules(state):
    """Load traffic rules for a state and sanitize text fields.

    This ensures any accidental HTML stored in the JSON does not
    appear as raw markup in the app UI.
    """

    file_path = os.path.join(DATA_PATH, "traffic_rules.json")

    with open(file_path, "r", encoding="utf-8") as file:
        rules = json.load(file)

    state_rules = rules.get(state, {})

    # Sanitize all textual fields to avoid raw HTML rendering
    clean_rules = {}
    for violation, fields in state_rules.items():
        if not isinstance(fields, dict):
            clean_rules[violation] = fields
            continue

        clean_fields = {}
        for k, v in fields.items():
            if isinstance(v, str):
                clean_fields[k] = _strip_html_tags(v)
            else:
                clean_fields[k] = v

        clean_rules[violation] = clean_fields

    return clean_rules
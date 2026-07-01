"""
utils.py - Frontend helper functions.
"""


def confidence_color(confidence: float) -> str:
    if confidence >= 80:
        return "#2e7d32"
    elif confidence >= 50:
        return "#e65100"
    return "#c62828"


def severity_label(severity: float) -> tuple[str, str]:
    if severity > 25:
        return "High", "#c62828"
    elif severity > 10:
        return "Moderate", "#e65100"
    return "Low", "#2e7d32"


def format_class_name(raw: str) -> str:
    return raw.replace("___", " - ").replace("_", " ")

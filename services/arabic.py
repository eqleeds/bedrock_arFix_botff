from arabic_reshaper import reshape
from bidi.algorithm import get_display


def fix_arabic(text):
    """
    Converts Arabic text into a Bedrock-friendly format.
    """

    if not text:
        return ""

    try:
        return get_display(
            reshape(text)
        )

    except Exception:
        return text

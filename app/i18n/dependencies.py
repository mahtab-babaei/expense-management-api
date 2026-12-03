from typing import Optional, Callable
from fastapi import Header
from app.i18n.translator import get_translator

SUPPORTED_LANGUAGES = {"fa", "en"}
DEFAULT_LANGUAGE = "fa"


def get_current_translator(
    accept_language: str | None = Header(default=None, alias="Accept-Language")
) -> Callable[[str], str]:
    """
    detects the request language and returns the appropriate translator.
    """
    if accept_language:
        for language in accept_language.split(","):
            lang = language.split(";")[0].strip().lower().split("-")[0]

            if lang in SUPPORTED_LANGUAGES:
                return get_translator(lang)

    return get_translator(DEFAULT_LANGUAGE)

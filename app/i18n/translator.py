import gettext
from pathlib import Path
from typing import Callable
from functools import lru_cache

@lru_cache(maxsize=None)
def get_translator(lang: str = "fa") -> Callable[[str], str]:
    # Path to the locales folder
    locales_dir = Path(__file__).parent / "locales"

    translation = gettext.translation(
        domain="messages",          # file name(messages.mo)
        localedir=str(locales_dir),
        languages=[lang],
        fallback=True               # if lang not found returns the original text
    )

    return translation.gettext

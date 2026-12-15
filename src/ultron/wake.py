"""Wake-word configuration for Friday's desktop listener.

The default wake word is "Friday". Friday's wake-word check transcribes short audio
bursts with a tiny Whisper model and looks for the word in the text, so any word works.
openWakeWord (the engine behind the `ultron-desktop` extra) is not used for this,
because it has no preset for "Friday".

Change it with the `FRIDAY_WAKE_WORD` environment variable (for example in `.env`).
Keep the alias table in step with `frontend/src/lib/wakeWord.ts`, the browser
HUD's copy.
"""

from __future__ import annotations

import os
import re

DEFAULT_WAKE_WORD = "Friday"

# Common speech-to-text mishearings, keyed by the lower-case wake word.
_ALIASES: dict[str, tuple[str, ...]] = {
    "friday": (
        "fridays",
        "fry day",
        "fri day",
        "fry-day",
        "friyay",
        "fridae",
        "fridy",
        "freyday",
        "fraiday",
    ),
}


def _clean(word: str) -> str:
    word = re.sub(r"[^\w '-]", " ", word, flags=re.UNICODE)
    return re.sub(r"\s+", " ", word).strip()[:40]


def wake_word() -> str:
    """The configured wake word (`FRIDAY_WAKE_WORD`, else "Friday")."""
    return _clean(os.environ.get("FRIDAY_WAKE_WORD", "")) or DEFAULT_WAKE_WORD


def wake_pattern(word: str | None = None) -> str:
    """Regex source (one capture group) for the wake word and its mishearings."""
    main = (_clean(word) if word else "") or wake_word()
    key = main.lower()
    variants = sorted({key, *_ALIASES.get(key, ())}, key=len, reverse=True)
    return "(" + "|".join(re.escape(v).replace(r"\ ", r"\s+") for v in variants) + ")"

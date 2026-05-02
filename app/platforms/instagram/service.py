"""Instagram business logic. Replace this stub with your own.

You can call any model/API you want here. Add your dependencies to
`requirements.txt` next to this file.
"""

from __future__ import annotations


def generate_caption(idea: str, vibe: str) -> dict:
    """Stub: returns a placeholder caption + hashtag list.

    Replace this with your real logic (LLM call, image analysis, etc.).
    """
    snippet = (idea or "").strip()[:280] or "your idea"
    return {
        "caption": (
            f"{snippet}\n\n"
            f"(Placeholder {vibe} caption — replace `service.py` "
            f"with your own model.)"
        ),
        "hashtags": [
            "#yourbrand",
            "#content",
            f"#{vibe.replace(' ', '')}",
        ],
    }

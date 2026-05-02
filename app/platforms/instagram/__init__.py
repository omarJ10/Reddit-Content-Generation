"""Instagram platform — caption + hashtags from a photo + idea.

Pattern Analytics — edit only this folder. Endpoints live under /api/instagram/.
"""

from __future__ import annotations

from fastapi import APIRouter, HTTPException

from ..registry import PlatformMeta, register
from .schemas import GenerateRequest
from .service import generate_caption

router = APIRouter()


@router.post("/generate")
async def generate(body: GenerateRequest) -> dict:
    try:
        return generate_caption(body.idea, body.vibe)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


register(
    PlatformMeta(
        id="instagram",
        label="Instagram",
        tagline="Captions and hashtags tuned for feeds and reels.",
        icon="◎",
        accent="#e1306c",
        owner="",
    ),
    router,
)

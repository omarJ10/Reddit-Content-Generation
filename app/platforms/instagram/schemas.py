"""Instagram-only schemas. Replace with whatever your inputs need."""

from pydantic import BaseModel, Field


class GenerateRequest(BaseModel):
    idea: str = Field(..., min_length=1, description="What the post is about")
    vibe: str = Field("aesthetic", description="aesthetic | bold | minimal | funny")

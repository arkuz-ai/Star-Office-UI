from __future__ import annotations

from pathlib import Path

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from .store import get_dashboard_state, snapshot_dashboard_state, submit_prompt, update_character


router = APIRouter(tags=["dashboard"])
templates = Jinja2Templates(directory=str(Path(__file__).resolve().parents[1] / "templates"))


class PromptRequest(BaseModel):
    prompt: str


class CharacterUpdateRequest(BaseModel):
    name: str
    sex: str
    hair_style: str
    hair_color: str


@router.get("/dashboard", response_class=HTMLResponse)
def dashboard_page(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        context={"request": request, "state": get_dashboard_state()},
    )


@router.get("/api/dashboard/state")
def dashboard_state() -> dict[str, object]:
    return snapshot_dashboard_state()


@router.post("/api/dashboard/prompt")
def dashboard_prompt(payload: PromptRequest) -> dict[str, object]:
    return submit_prompt(payload.prompt)


@router.post("/api/dashboard/characters/{character_id}")
def dashboard_character_update(character_id: str, payload: CharacterUpdateRequest) -> dict[str, object]:
    return update_character(character_id, payload.name, payload.sex, payload.hair_style, payload.hair_color)


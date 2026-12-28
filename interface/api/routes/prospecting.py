from fastapi import APIRouter, Query
from pydantic import BaseModel, Field
from provider import (get_user_area, load_categories, matches_preferences, new_prospecting,
                  prioritize_leads, search_businesses, search_regions, suggest_categories, Lead)

router = APIRouter(tags=["Prospecção"])

class SearchRequest(BaseModel):
    categories: str | list[str]
    city: str = Field(min_length=1)
    state: str = Field(min_length=1)
    bbox: tuple[float, float, float, float]
    max_workers: int = Field(default=5, ge=1, le=50)
    parts: int = Field(default=5, ge=1, le=100)

class ProspectRequest(SearchRequest):
    preferences: dict | None = None
    save: bool = True

class RegionsRequest(BaseModel):
    categories: str | list[str]
    regions: list[dict]
    max_workers: int = Field(default=2, ge=1, le=50)

class PriorityRequest(BaseModel):
    leads: list[Lead]
    preferences: dict = Field(default_factory=dict)

@router.get("/categories")
def categories():
    return load_categories()

@router.get("/categories/suggest")
def suggestions(text: str = "", limit: int = Query(20, ge=1)):
    return suggest_categories(text, limit)

@router.get("/area")
def area(radius_km: float = Query(1, gt=0)):
    return get_user_area(radius_km)

@router.post("/new-prospecting")
def prospect(body: ProspectRequest):
    return new_prospecting(**body.model_dump())

@router.post("/search-businesses")
def businesses(body: SearchRequest):
    return search_businesses(**body.model_dump())

@router.post("/search-regions")
def regions(body: RegionsRequest):
    return search_regions(**body.model_dump())

@router.post("/prioritize")
def prioritize(body: PriorityRequest):
    preferred, remaining = prioritize_leads(body.leads, body.preferences)
    return {"preferred": preferred, "remaining": remaining}

@router.post("/matches-preferences")
def matches(body: PriorityRequest):
    return [matches_preferences(lead, body.preferences) for lead in body.leads]

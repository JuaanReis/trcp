from .priority import prioritize_leads
from .service import search_businesses
if __package__ and "." in __package__:
    from ..provider.database import init_db, save_leads
else:
    from provider.database import init_db, save_leads

def new_prospecting(
    categories: str | list[str],
    city: str,
    state: str,
    bbox: tuple[float, float, float, float],
    *,
    max_workers: int = 5,
    parts: int = 5,
    preferences: dict | None = None,
    save: bool = True,
) -> dict:
    leads = search_businesses(
        categories=categories,
        city=city,
        state=state,
        bbox=bbox,
        max_workers=max_workers,
        parts=parts,
    )
    saved = 0
    if save:
        init_db()
        saved = save_leads(leads)
    preferred, remaining = prioritize_leads(leads, preferences or {})
    return {
        "leads": leads,
        "saved": saved,
        "preferred": preferred,
        "remaining": remaining,
    }

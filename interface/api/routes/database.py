from fastapi import APIRouter
from provider.database import get_statistics, init_db, list_leads, save_leads
from provider import Lead

router = APIRouter(tags=["Leads"])

@router.get("/leads")
def leads():
    init_db()
    return list_leads()

@router.post("/leads")
def save(body: list[Lead]):
    init_db()
    return {"saved": save_leads(body)}

@router.get("/statistics")
def statistics():
    init_db()
    return get_statistics()

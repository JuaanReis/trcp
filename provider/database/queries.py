import json
from datetime import datetime
if __package__ and __package__.count(".") > 1:
    from ...core.lead_model import Lead
else:
    from core.lead_model import Lead
from .connection import connection

def list_leads() -> list[Lead]:
    with connection() as conn:
        rows = conn.execute("""
            SELECT *
            FROM leads
            ORDER BY id DESC
        """).fetchall()

    return [
        Lead(
            name=row["name"],
            category=row["category"],
            location=row["location"],
            website=row["website"],
            phone=row["phone"],
            social_profiles=json.loads(row["social_profiles"]),
            score=row["score"],
            status=row["status"],
            created_at=datetime.fromisoformat(row["created_at"]),
        )
        for row in rows
    ]

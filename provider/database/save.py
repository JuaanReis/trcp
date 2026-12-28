import json
if __package__ and __package__.count(".") > 1:
    from ...core.lead_model import Lead
else:
    from core.lead_model import Lead
from .connection import connection

def save_leads(leads: list[Lead]) -> int:
    """Salva uma busca inteira em uma única transação."""
    rows = [
        (
            lead.name,
            lead.category,
            lead.location,
            lead.website,
            lead.phone,
            json.dumps(lead.social_profiles, ensure_ascii=False),
            lead.score,
            lead.status,
            lead.created_at.isoformat(),
        )
        for lead in leads
    ]

    with connection() as conn:
        conn.executemany("""
            INSERT INTO leads (
                name, category, location, website, phone,
                social_profiles, score, status, created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, rows)

    return len(rows)

from enum import Enum
from fastapi import APIRouter, Response
from provider import export_leads
from provider.database import init_db, list_leads

router = APIRouter(tags=["Leads"])

class ExportFormat(str, Enum):
    csv = "csv"
    json = "json"
    xlsx = "xlsx"
    docx = "docx"

MEDIA_TYPES = {
    "csv": "text/csv",
    "json": "application/json",
    "xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    "docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
}

@router.get("/leads/export")
def export(format: ExportFormat = ExportFormat.csv):
    init_db()
    content = export_leads(list_leads(), format.value)
    return Response(
        content=content,
        media_type=MEDIA_TYPES[format.value],
        headers={"Content-Disposition": f'attachment; filename="leads.{format.value}"'},
    )

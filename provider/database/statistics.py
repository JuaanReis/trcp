from .connection import connection

def get_statistics() -> dict:
    with connection() as conn:
        summary = dict(conn.execute("""
            SELECT
                COUNT(*) AS total,
                COALESCE(SUM(
                    CASE WHEN TRIM(COALESCE(website, '')) != ''
                    THEN 1 ELSE 0 END
                ), 0) AS with_website,
                COALESCE(SUM(
                    CASE WHEN TRIM(COALESCE(phone, '')) != ''
                    THEN 1 ELSE 0 END
                ), 0) AS with_phone,
                COALESCE(SUM(
                    CASE
                        WHEN TRIM(COALESCE(website, '')) != ''
                         AND TRIM(COALESCE(phone, '')) != ''
                        THEN 1 ELSE 0
                    END
                ), 0) AS with_both,
                COALESCE(AVG(score), 0) AS average_score
            FROM leads
        """).fetchone())

        statuses = [
            dict(row)
            for row in conn.execute("""
                SELECT status, COUNT(*) AS total
                FROM leads
                GROUP BY status
                ORDER BY total DESC, status
            """).fetchall()
        ]

        category_rows = conn.execute("""
            SELECT category, COUNT(*) AS total
            FROM leads
            GROUP BY category
        """).fetchall()

    categories = {}

    for row in category_rows:
        labels = {
            label.strip()
            for label in row["category"].split(",")
            if label.strip()
        }

        for label in labels:
            categories[label] = categories.get(label, 0) + row["total"]

    summary["without_website"] = (
        summary["total"] - summary["with_website"]
    )
    summary["without_phone"] = (
        summary["total"] - summary["with_phone"]
    )
    summary["without_contact"] = (
        summary["total"]
        - summary["with_website"]
        - summary["with_phone"]
        + summary["with_both"]
    )

    return {
        "summary": summary,
        "statuses": statuses,
        "categories": sorted(
            categories.items(),
            key=lambda item: (-item[1], item[0]),
        ),
    }

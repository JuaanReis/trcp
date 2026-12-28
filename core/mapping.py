from .lead_model import Lead
import re

def _parse_phone(phone: str) -> str | None:
    digits = re.sub(r"\D", "", phone)

    if digits.startswith("55") and len(digits) in (12, 13):
        digits = digits[2:]

    if len(digits) not in (10, 11):
        return None

    ddd = digits[:2]
    number = digits[2:]

    if len(number) == 8:
        return f"({ddd}) {number[:4]}-{number[4:]}"

    if len(number) == 9:
        return f"({ddd}) {number[:5]}-{number[5:]}"

    return None

def create_leads(
    batches: list[tuple[dict, list[dict]]],
    selected: list[dict],
) -> list:
    objects = {}
    for region, elements in batches:
        for element in elements:
            if element.get("type") not in {"node", "way", "relation"}:
                continue

            identifier = f"osm:{element['type']}:{element['id']}"
            if identifier not in objects:
                objects[identifier] = {
                    "region": region,
                    "tags": {},
                }

            tags = objects[identifier]["tags"]
            for key, value in element.get("tags", {}).items():
                if value and not tags.get(key):
                    tags[key] = value

    leads = []
    for item in objects.values():
        tags = item["tags"]
        region = item["region"]
        name = tags.get("name")
        if not name:
            continue

        matched = [
            category["label"]
            for category in selected
            if any(
                tags.get(condition["key"]) == condition["value"]
                for condition in category["filters"]
            )
        ]

        if not matched:
            continue

        phone = tags.get("phone") or tags.get("contact:phone")
        phone = _parse_phone(phone) if phone else None

        social_profiles = []
        for key in ("contact:instagram", "instagram"):
            value = tags.get(key)
            if value:
                profile = value.strip()
                if profile and profile not in social_profiles:
                    social_profiles.append(profile)

        leads.append(Lead(
            social_profiles=social_profiles,
            name=name,
            category=", ".join(matched),
            location=f"{region['city']}, {region['state']}",
            website=(
                tags.get("website")
                or tags.get("contact:website")
            ),
            phone=phone
        ))
    return leads

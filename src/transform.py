def clean_records(records: list[dict]) -> list[dict]:
    """Deduplicate records by id and trim string fields (Bronze -> Silver)."""
    seen_ids = set()
    cleaned = []

    for row in records:
        record_id = row.get("id")
        if record_id is None or record_id in seen_ids:
            continue
        seen_ids.add(record_id)
        cleaned.append({
            "id": record_id,
            "name": str(row.get("name", "")).strip().title(),
            "status": str(row.get("status", "")).strip().upper(),
        })

    return cleaned

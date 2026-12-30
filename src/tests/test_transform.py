from src.transform import clean_records


def test_clean_records_deduplicates_and_formats():
    raw = [
        {"id": 1, "name": "  aman chavan ", "status": "active"},
        {"id": 1, "name": "duplicate", "status": "inactive"},
        {"id": None, "name": "missing id", "status": "active"},
        {"id": 2, "name": "fabric pipeline", "status": " done "},
    ]

    result = clean_records(raw)

    assert result == [
        {"id": 1, "name": "Aman Chavan", "status": "ACTIVE"},
        {"id": 2, "name": "Fabric Pipeline", "status": "DONE"},
    ]


def test_clean_records_empty_input():
    assert clean_records([]) == []

def parse_items(json_data):
    if not json_data:
        return []

    parsed = []

    for item in json_data:
        parsed.append({
            "name": item.get("name", ""),
            "brewery_type": item.get("brewery_type", ""),
            "city": item.get("city", ""),
            "state": item.get("state", ""),
            "country": item.get("country", ""),
            "website": item.get("website_url", "")
        })

    return parsed

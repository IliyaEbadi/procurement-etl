def clean_item(data):
    return {
        "name": data["name"].strip() if data["name"] else "",
        "brewery_type": data["brewery_type"] or "unknown",
        "city": data["city"] or "",
        "state": data["state"] or "",
        "country": data["country"] or "",
        "website": data["website"] or ""
    }

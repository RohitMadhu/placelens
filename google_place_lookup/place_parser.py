import json
from urllib.parse import quote_plus

GOOGLE_MAP_SEARCH_URL = "https://www.google.com/search?tbm=map&q="


def build_map_search_url(query):
    return GOOGLE_MAP_SEARCH_URL + quote_plus(query)


def parse_map_search_payload(text):
    if text.startswith(")]}'"):
        text = text[4:]
    return json.loads(text)


def iter_lists(node):
    if isinstance(node, list):
        yield node
        for child in node:
            yield from iter_lists(child)


def is_summary_candidate(node):
    if not isinstance(node, list) or len(node) < 12:
        return False

    title = node[11] if len(node) > 11 else None
    coords = node[9] if len(node) > 9 else None
    website = node[7] if len(node) > 7 else None
    address_bits = node[2] if len(node) > 2 else None

    has_coords = (
        isinstance(coords, list)
        and len(coords) >= 4
        and isinstance(coords[2], (int, float))
        and isinstance(coords[3], (int, float))
    )
    has_website = (
        isinstance(website, list)
        and len(website) > 0
        and isinstance(website[0], str)
        and website[0].startswith("http")
    )
    has_address = isinstance(address_bits, list) and any(
        isinstance(part, str) and part for part in address_bits
    )
    return isinstance(title, str) and (has_coords or has_website or has_address)


def extract_summary(payload):
    try:
        primary = payload[0][1][0][-1]
    except (IndexError, TypeError):
        primary = None

    if is_summary_candidate(primary):
        return primary

    for candidate in iter_lists(payload):
        if is_summary_candidate(candidate):
            return candidate
    return None


def find_first_string(node, predicate):
    if isinstance(node, str) and predicate(node):
        return node
    if isinstance(node, list):
        for child in node:
            value = find_first_string(child, predicate)
            if value:
                return value
    return None


def index_get(array, *argv):
    try:
        for index in argv:
            array = array[index]
        return array
    except (IndexError, TypeError):
        return None


def get_address(summary):
    if len(summary) > 19 and isinstance(summary[19], str) and summary[19]:
        return summary[19]
    if len(summary) > 2 and isinstance(summary[2], list):
        parts = [part for part in summary[2] if isinstance(part, str) and part]
        if parts:
            return ", ".join(parts)
    return None


def get_coords(summary):
    if len(summary) > 9 and isinstance(summary[9], list) and len(summary[9]) >= 4:
        lat = summary[9][2]
        lng = summary[9][3]
        if isinstance(lat, (int, float)) and isinstance(lng, (int, float)):
            return [lat, lng]
    return None


def get_website(summary):
    if len(summary) > 7 and isinstance(summary[7], list) and summary[7]:
        website = summary[7][0]
        if isinstance(website, str) and website.startswith("http"):
            return website.split("?")[0]
    return None


def get_rating(summary):
    if len(summary) > 4 and isinstance(summary[4], list) and len(summary[4]) > 7:
        rating = summary[4][7]
        if isinstance(rating, (int, float)):
            return rating
    return None


def get_url(summary):
    return find_first_string(
        summary,
        lambda value: value.startswith("https://www.google.com/maps/preview/place/"),
    )


def get_open_hours(summary):
    hours_data = index_get(summary, 203)
    if not isinstance(hours_data, list):
        return {}

    open_hours = {}
    day_block = index_get(hours_data, 0, 0)
    day_name_value = index_get(day_block, 0)
    day_hours = index_get(day_block, 3, 0, 0)
    if isinstance(day_name_value, str) and isinstance(day_hours, str):
        open_hours["Hours"] = {day_name_value: day_hours.replace("\u202f", " ")}

    for path in ((1, 4, 0), (1, 5, 0), (1, 8, 0)):
        current = index_get(hours_data, *path)
        if isinstance(current, str):
            open_hours["Currently"] = current.replace("\u202f", " ")
            break

    return open_hours


def get_values_from_payloads(query, map_payload):
    summary = extract_summary(map_payload)
    if summary is None:
        raise ValueError(
            "Google search did not return a parseable place summary. "
            "Try a more specific query including the place name and city."
        )

    title = summary[11] if len(summary) > 11 else query

    result = {
        "title": title,
        "url": get_url(summary),
        "coords": get_coords(summary),
        "address": get_address(summary),
        "website": get_website(summary),
        "phone_number": None,
        "rating": get_rating(summary),
        "open_hours": get_open_hours(summary),
    }
    return result


def get_values_from_response_texts(query, map_text):
    map_payload = parse_map_search_payload(map_text)
    return get_values_from_payloads(query, map_payload)

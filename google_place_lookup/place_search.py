from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

try:
    from .place_parser import (
        build_map_search_url,
        get_values_from_payloads,
        parse_map_search_payload,
    )
except ImportError:  # pragma: no cover - direct script usage
    from place_parser import (
        build_map_search_url,
        get_values_from_payloads,
        parse_map_search_payload,
    )

DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/122.0.0.0 Safari/537.36"
    )
}


class GoogleRequestError(RuntimeError):
    pass


def fetch_text(url):
    request = Request(url, headers=DEFAULT_HEADERS)
    try:
        with urlopen(request, timeout=30) as response:
            return response.read().decode("utf-8")
    except (HTTPError, URLError) as exc:
        raise GoogleRequestError(str(exc)) from exc


def fetch_map_search_payload(query):
    return parse_map_search_payload(fetch_text(build_map_search_url(query)))


def get_values(query):
    map_payload = fetch_map_search_payload(query)
    return get_values_from_payloads(
        query=query,
        map_payload=map_payload,
    )

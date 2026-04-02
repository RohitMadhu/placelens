from placelens.place_parser import (
    get_values_from_payloads,
    parse_map_search_payload,
)


def make_summary():
    summary = [None] * 204
    summary[4] = [None] * 8
    summary[4][7] = 4.6
    summary[7] = ["https://www.costco.co.kr/store?ref=maps"]
    summary[9] = [None, None, 37.4618756, 127.0361402]
    summary[11] = "Costco Wholesale Yangjae"
    summary[19] = "159 Yangjae-daero, Seocho District, Seoul, South Korea"
    summary[20] = (
        "https://www.google.com/maps/preview/place/Costco+Wholesale+Yangjae"
    )
    summary[203] = [
        [["Monday", None, None, [["9\u202fAM-10\u202fPM"]]]],
        [None, None, None, None, ["Open \u00b7 Closes 10\u202fPM"]],
    ]
    return summary


def test_parse_map_search_payload_strips_xssi_prefix():
    payload = parse_map_search_payload(")]}'[[1,2,3]]")

    assert payload == [[1, 2, 3]]


def test_get_values_from_payloads_extracts_place_fields():
    payload = [[None, [[make_summary()]]]]

    result = get_values_from_payloads("Costco Wholesale Yangjae", payload)

    assert result == {
        "title": "Costco Wholesale Yangjae",
        "url": "https://www.google.com/maps/preview/place/Costco+Wholesale+Yangjae",
        "coords": [37.4618756, 127.0361402],
        "address": "159 Yangjae-daero, Seocho District, Seoul, South Korea",
        "website": "https://www.costco.co.kr/store",
        "phone_number": None,
        "rating": 4.6,
        "open_hours": {
            "Hours": {"Monday": "9 AM-10 PM"},
            "Currently": "Open \u00b7 Closes 10 PM",
        },
    }

import argparse
import json
import sys

try:
    from .place_search import GoogleRequestError, get_values
except ImportError:  # pragma: no cover - direct script usage
    from place_search import GoogleRequestError, get_values


def lookup_place(query):
    normalized_query = (query or "").strip()
    if not normalized_query:
        raise ValueError("Missing required query value")
    return get_values(normalized_query)


search = lookup_place


def _build_parser():
    parser = argparse.ArgumentParser(
        prog="google-place-lookup",
        description="Fetch Google place details for a query.",
    )
    parser.add_argument(
        "query",
        nargs="+",
        help="Place search query, for example: Costco Wholesale Yangjae",
    )
    parser.add_argument(
        "--compact",
        action="store_true",
        help="Print compact JSON instead of pretty JSON.",
    )
    return parser


def main(argv=None):
    parser = _build_parser()
    args = parser.parse_args(argv)
    query = " ".join(args.query).strip()

    try:
        result = lookup_place(query)
    except ValueError as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2
    except GoogleRequestError as exc:
        print(
            json.dumps(
                {
                    "error": "Upstream Google request failed",
                    "details": str(exc),
                }
            ),
            file=sys.stderr,
        )
        return 3
    except Exception as exc:
        print(
            json.dumps(
                {
                    "error": "Unexpected error",
                    "details": str(exc),
                }
            ),
            file=sys.stderr,
        )
        return 1

    indent = None if args.compact else 2
    print(json.dumps(result, indent=indent, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

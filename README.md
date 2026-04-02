# google-place-lookup

`google-place-lookup` is the clean Python package in this workspace.

It is intentionally small:

- standard-library-only
- no Flask server
- no browser automation
- no `popular_times` field

It performs a best-effort Google place lookup and returns the fields this path
extracts reliably today:

- `title`
- `url`
- `coords`
- `address`
- `website`
- `phone_number`
- `rating`
- `open_hours`

## Run It

From this project directory:

```bash
python3 app.py "Costco Wholesale Yangjae"
```

Or as a module:

```bash
python3 -m google_place_lookup "Costco Wholesale Yangjae"
```

## Use It As A Library

```python
from google_place_lookup import lookup_place

result = lookup_place("Costco Wholesale Yangjae")
```

## Install It

```bash
python3 -m pip install .
google-place-lookup "Costco Wholesale Yangjae"
```

## Notes

- This package depends on undocumented Google response formats, so it should be
  treated as best-effort rather than a stable API client.
- The browser-backed Thorium/CDP experiments live in the separate
  `../thorium-cdp-experiments` project.

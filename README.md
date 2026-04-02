# placelens

`placelens` is a Python package that performs a best-effort Google place lookup and returns the fields this path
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
python3 -m placelens "Costco Wholesale Yangjae"
```

## Use It As A Library

```python
from placelens import lookup_place

result = lookup_place("Costco Wholesale Yangjae")
```

## Install It

```bash
python3 -m pip install .
placelens "Costco Wholesale Yangjae"
```

## Test It

```bash
python3 -m pip install -e ".[dev]"
pytest
```

## Notes

- This package depends on undocumented Google response formats, so it should be
  treated as best-effort rather than a stable API client.

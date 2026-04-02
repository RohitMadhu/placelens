from pathlib import Path

from setuptools import setup


README = Path(__file__).with_name("README.md").read_text(encoding="utf-8")


setup(
    name="google-place-lookup",
    version="0.1.0",
    description="Best-effort, zero-dependency Google place details lookup CLI and library.",
    long_description=README,
    long_description_content_type="text/markdown",
    packages=["google_place_lookup"],
    python_requires=">=3.9",
    entry_points={
        "console_scripts": [
            "google-place-lookup=google_place_lookup.app:main",
        ]
    },
)

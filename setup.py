from pathlib import Path

from setuptools import setup


README = Path(__file__).with_name("README.md").read_text(encoding="utf-8")


setup(
    name="placelens",
    version="0.1.0",
    description="Best-effort, zero-dependency Google place details lookup CLI and library.",
    long_description=README,
    long_description_content_type="text/markdown",
    packages=["placelens"],
    python_requires=">=3.9",
    extras_require={
        "dev": [
            "pytest",
        ]
    },
    entry_points={
        "console_scripts": [
            "placelens=placelens.app:main",
        ]
    },
)

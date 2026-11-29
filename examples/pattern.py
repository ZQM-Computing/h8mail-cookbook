#!/usr/bin/env python3
"""Normalize an h8mail breach hit without contacting any service.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"email":"person@example.test","source":"paste","date":"2025-01-01"}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    return {"email": data["email"], "source": data.get("source", ""), "date": data.get("date", "")}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))

# Installation and runtime prerequisites

## Offline pattern

The bundled h8mail breach-hit fixture is normalized with Python's standard library. It does not require h8mail, a breach provider, API credentials, an email address, or network access:

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional h8mail tool

The README lists h8mail in historical fleet tooling but does not pin a version or dependencies. Follow the official [h8mail upstream repository](https://github.com/khast3x/h8mail), select a known release/commit, review current source-provider integrations, and install in an isolated environment with exact dependency pins.

Breach searches can expose highly sensitive personal data. Only check an email address you own or have explicit authority to assess. Never place real breach records, credentials, or API keys in fixtures, logs, issue comments, or public repositories. Use synthetic records for local validation and follow provider terms and applicable data-handling rules.

**Status: offline fixture runnable; h8mail versioned install and live provider access remain unverified.**

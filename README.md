# resume-screener

Upload CVs and rank them against job criteria. FastAPI accepts single or
**bulk** uploads, extracts text, and scores each resume by keyword overlap
with your criteria string.

I built this after manually skimming 80 PDFs for a hire — wanted something
I could run locally without sending candidate data to an API. The default
**LLM stub** is deterministic keyword matching; point `OPENAI_BASE_URL` at
Ollama when you want real summaries.

## Run

```bash
pip install -e .
resume-screener
# API at http://localhost:8000  docs at /docs
```

### Single upload

```bash
curl -F "criteria=Python FastAPI PostgreSQL" \
     -F "file=@alice.txt" \
     http://localhost:8000/screen
```

### Bulk upload

```bash
curl -F "criteria=Rust systems programming" \
     -F "files=@a.txt" \
     -F "files=@b.txt" \
     http://localhost:8000/screen/bulk
```

Response is sorted by score descending.

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/health` | GET | Liveness |
| `/screen` | POST | One CV + criteria form fields |
| `/screen/bulk` | POST | Multiple `files` + criteria |

## Layout

```
resume-screener/
├── src/resumescreener/
│   ├── main.py       FastAPI routes
│   ├── screener.py   Offline ranking stub
│   └── parser.py     Text extraction
├── tests/test_screener.py
└── pyproject.toml
```

## Tests

```bash
pip install -e ".[dev]"  # or: pip install pytest httpx
pytest -q
```

## License

MIT — see [LICENSE](LICENSE).

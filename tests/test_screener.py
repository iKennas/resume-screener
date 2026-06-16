from fastapi.testclient import TestClient

from resumescreener.main import app
from resumescreener.screener import rank_resume

client = TestClient(app)


def test_rank_resume_scores_overlap():
    cv = "Senior Python engineer with FastAPI, PostgreSQL, and Docker experience."
    criteria = "Python FastAPI PostgreSQL Kubernetes"
    r = rank_resume("alice.txt", cv, criteria)
    assert r.score > 50
    assert "python" in r.matched
    assert "fastapi" in r.matched


def test_screen_one_endpoint():
    resp = client.post(
        "/screen",
        data={"criteria": "Python React AWS"},
        files={"file": ("bob.txt", b"Backend dev: Python, Django, AWS", "text/plain")},
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["filename"] == "bob.txt"
    assert body["score"] >= 33


def test_screen_bulk_endpoint():
    resp = client.post(
        "/screen/bulk",
        data={"criteria": "Rust systems programming"},
        files=[
            ("files", ("a.txt", b"I write Rust for systems work", "text/plain")),
            ("files", ("b.txt", b"Frontend React developer", "text/plain")),
        ],
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["count"] == 2
    assert body["rankings"][0]["filename"] == "a.txt"
    assert body["rankings"][0]["score"] >= body["rankings"][1]["score"]

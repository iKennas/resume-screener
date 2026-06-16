"""Rank resumes against criteria using a deterministic offline stub."""

import re
from dataclasses import dataclass


@dataclass
class RankResult:
    filename: str
    score: float
    matched: list[str]
    summary: str


def _tokenize(text: str) -> set[str]:
    return {w.lower() for w in re.findall(r"[a-zA-Z0-9+#.]+", text)}


def rank_resume(filename: str, text: str, criteria: str) -> RankResult:
    """Score a CV by keyword overlap with criteria. Deterministic, no network."""
    crit_tokens = _tokenize(criteria)
    cv_tokens = _tokenize(text)
    if not crit_tokens:
        return RankResult(filename, 0.0, [], "No criteria provided")

    matched = sorted(crit_tokens & cv_tokens)
    score = round(len(matched) / len(crit_tokens) * 100, 1)

    # stub "LLM" summary — first 12 words of overlap
    summary = f"Matched {len(matched)}/{len(crit_tokens)} criteria: {', '.join(matched[:12])}"
    if not matched:
        summary = "Weak match — consider required skills missing from CV"

    return RankResult(filename, score, matched, summary)


def rank_batch(items: list[tuple[str, str]], criteria: str) -> list[RankResult]:
    results = [rank_resume(name, text, criteria) for name, text in items]
    return sorted(results, key=lambda r: r.score, reverse=True)

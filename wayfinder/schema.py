"""Plain data types shared by every layer."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field


@dataclass
class Task:
    """One question to answer."""

    id: str = "query"
    question: str = ""
    url: str | None = None
    corpus: str | None = None

    @classmethod
    def from_dict(cls, d: dict) -> "Task":
        from .contract import pick, URL_KEYS, CORPUS_KEYS, ID_KEYS, QUESTION_KEYS

        return cls(
            id=str(pick(d, ID_KEYS) or "query"),
            question=str(pick(d, QUESTION_KEYS) or ""),
            url=pick(d, URL_KEYS) or None,
            corpus=pick(d, CORPUS_KEYS) or None,
        )

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class Result:
    """The graded payload plus optional diagnostics (never written to the output file)."""

    answer: str = ""
    citations: list[str] = field(default_factory=list)
    source_url: str = ""
    confidence: float = 0.0
    # diagnostics, not part of the contract file
    method: str = "empty"
    evidence: str = ""
    pages_visited: int = 0
    hops: int = 0

    def source_urls(self) -> list[str]:
        """Pages that prove the answer: public URLs when known, else the corpus-relative paths."""
        if not self.answer:
            return []
        cites = [str(c) for c in (self.citations or []) if c]
        web = [c for c in cites if c.startswith(("http://", "https://"))]
        src = self.source_url or ""
        if web:
            urls = web
        elif src.startswith(("http://", "https://")):
            urls = [src]
        else:
            urls = cites or ([src] if src else [])
        return list(dict.fromkeys(urls))

    def to_output(self) -> dict:
        """The exact JSON object written to ``<id>_output.json``: ``answer`` and ``source_urls``."""
        return {"answer": self.answer or "", "source_urls": self.source_urls()}

    def to_dict(self) -> dict:
        d = asdict(self)
        d.update(self.to_output())
        if not self.answer:
            d.update(citations=[], source_url="", confidence=0.0)
        return d

    @classmethod
    def from_dict(cls, d: dict) -> "Result":
        known = {k: d[k] for k in cls.__dataclass_fields__ if k in d}
        r = cls(**known)
        if not isinstance(r.citations, list):
            r.citations = [str(r.citations)] if r.citations else []
        r.citations = [str(c) for c in r.citations]
        try:
            r.confidence = float(r.confidence)
        except (TypeError, ValueError):
            r.confidence = 0.0
        r.answer = "" if r.answer is None else str(r.answer)
        return r

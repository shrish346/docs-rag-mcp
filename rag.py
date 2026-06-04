"""TF-IDF retrieval over md files"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass
from pathlib import Path

TOKEN_RE = re.compile(r"[a-z0-9]+")


@dataclass(frozen=True)
class Chunk:
    path: str
    index: int
    text: str


@dataclass(frozen=True)
class SearchHit:
    path: str
    chunk_index: int
    score: float
    excerpt: str

# tokenize text into words
def _tokenize(text: str) -> list[str]:
    return TOKEN_RE.findall(text.lower())

# greedily chunk text into paragraphs, max 800 chars per chunk
def _chunk_text(text: str, max_chars: int = 800) -> list[str]:
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    chunks: list[str] = []
    current: list[str] = []
    size = 0

    for para in paragraphs:
        if size + len(para) > max_chars and current:
            chunks.append("\n\n".join(current))
            current = [para]
            size = len(para)
        else:
            current.append(para)
            size += len(para) + 2

    if current:
        chunks.append("\n\n".join(current))

    return chunks or [text.strip()] if text.strip() else []

# index the documents
class DocIndex:
    def __init__(self, docs_dir: Path) -> None:
        self.docs_dir = docs_dir.resolve()
        self.chunks: list[Chunk] = []
        self.df: dict[str, int] = {}
        self.tf_vectors: list[dict[str, float]] = []
        self._rebuild()

    def _rebuild(self) -> None:
        self.chunks = []
        self.df = {}
        self.tf_vectors = []

        if not self.docs_dir.is_dir():
            return

        for path in sorted(self.docs_dir.rglob("*.md")):
            rel = path.relative_to(self.docs_dir).as_posix()
            raw = path.read_text(encoding="utf-8", errors="replace")
            for i, piece in enumerate(_chunk_text(raw)):
                self.chunks.append(Chunk(path=rel, index=i, text=piece))

        for chunk in self.chunks:
            counts: dict[str, int] = {}
            for token in _tokenize(chunk.text):
                counts[token] = counts.get(token, 0) + 1
            total = sum(counts.values()) or 1
            tf = {t: c / total for t, c in counts.items()}
            self.tf_vectors.append(tf)
            for token in counts:
                self.df[token] = self.df.get(token, 0) + 1

        self.n_docs = max(len(self.chunks), 1)

    # search the index for top k chunks
    def search(self, query: str, k: int = 5) -> list[SearchHit]:
        if not self.chunks:
            return []

        q_tokens = _tokenize(query)
        if not q_tokens:
            return []

        q_counts: dict[str, int] = {}
        for token in q_tokens:
            q_counts[token] = q_counts.get(token, 0) + 1
        q_total = sum(q_counts.values()) or 1
        q_vec = {t: c / q_total for t, c in q_counts.items()}

        scores: list[tuple[int, float]] = []
        for idx, tf in enumerate(self.tf_vectors):
            dot = sum(
                q_vec.get(t, 0) * tf.get(t, 0) * math.log((self.n_docs + 1) / (self.df.get(t, 0) + 1))
                for t in set(q_vec) | set(tf)
            )
            q_norm = math.sqrt(sum(v * v for v in q_vec.values())) or 1.0
            d_norm = math.sqrt(
                sum(
                    (tf.get(t, 0) * math.log((self.n_docs + 1) / (self.df.get(t, 0) + 1))) ** 2
                    for t in tf
                )
            ) or 1.0
            score = dot / (q_norm * d_norm)
            if score > 0:
                scores.append((idx, score))

        scores.sort(key=lambda x: x[1], reverse=True)
        hits: list[SearchHit] = []
        for idx, score in scores[:k]:
            chunk = self.chunks[idx]
            excerpt = chunk.text[:400] + ("…" if len(chunk.text) > 400 else "")
            hits.append(
                SearchHit(
                    path=chunk.path,
                    chunk_index=chunk.index,
                    score=round(score, 4),
                    excerpt=excerpt,
                )
            )
        return hits

    # get the full text of a document
    def read_doc(self, path: str) -> str:
        safe = Path(path)
        if safe.is_absolute() or ".." in safe.parts:
            raise ValueError(f"Invalid path: {path}")
        full = (self.docs_dir / safe).resolve()
        if not str(full).startswith(str(self.docs_dir)):
            raise ValueError(f"Invalid path: {path}")
        if not full.is_file():
            raise FileNotFoundError(path)
        return full.read_text(encoding="utf-8", errors="replace")

    # list all the paths in the index - not used in the server rn but here in case i need it later
    def list_paths(self) -> list[str]:
        return sorted({c.path for c in self.chunks})

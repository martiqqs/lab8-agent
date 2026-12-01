import math
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

KNOWLEDGE_DIR = Path(__file__).parent / "knowledge"

WORD_RE = re.compile(r"[a-zа-яіїєґ0-9']+", re.IGNORECASE)
STOP_WORDS = {
    "і", "й", "та", "в", "у", "на", "з", "із", "до", "за", "що", "як", "який",
    "яка", "яке", "які", "це", "чи", "не", "по", "для", "від", "а", "the",
}  # fmt: skip
STEM_LENGTH = 6


@dataclass(frozen=True)
class Chunk:
    source: str
    title: str
    text: str


@dataclass(frozen=True)
class SearchResult:
    chunk: Chunk
    score: float


def tokenize(text: str) -> list[str]:
    """Lowercase words, drop stop words, cut endings (simple Ukrainian stemming)."""
    words = (w.lower().replace("'", "") for w in WORD_RE.findall(text))
    return [w[:STEM_LENGTH] for w in words if w not in STOP_WORDS and len(w) > 1]


def split_markdown(source: str, text: str) -> list[Chunk]:
    """Split a markdown document into chunks by '##' headings."""
    chunks: list[Chunk] = []
    for part in re.split(r"^## ", text, flags=re.MULTILINE)[1:]:
        title, _, body = part.partition("\n")
        chunks.append(Chunk(source=source, title=title.strip(), text=body.strip()))
    return chunks


class KnowledgeBase:
    """Lexical BM25 search over markdown documents."""

    def __init__(self, chunks: list[Chunk], k1: float = 1.5, b: float = 0.75) -> None:
        self._chunks = chunks
        self._k1 = k1
        self._b = b
        self._docs = [tokenize(c.title + " " + c.text) for c in chunks]
        self._avg_len = sum(map(len, self._docs)) / max(len(self._docs), 1)
        df: Counter[str] = Counter()
        for doc in self._docs:
            df.update(set(doc))
        n = len(self._docs)
        self._idf = {t: math.log(1 + (n - f + 0.5) / (f + 0.5)) for t, f in df.items()}

    @classmethod
    def from_directory(cls, directory: Path = KNOWLEDGE_DIR) -> "KnowledgeBase":
        chunks: list[Chunk] = []
        for path in sorted(directory.glob("*.md")):
            chunks.extend(split_markdown(path.name, path.read_text(encoding="utf-8")))
        return cls(chunks)

    def _score(self, query: list[str], doc: list[str]) -> float:
        tf = Counter(doc)
        norm = self._k1 * (1 - self._b + self._b * len(doc) / self._avg_len)
        score = 0.0
        for term in query:
            if term in tf:
                f = tf[term]
                score += self._idf[term] * f * (self._k1 + 1) / (f + norm)
        return score

    def search(self, query: str, k: int = 3) -> list[SearchResult]:
        terms = tokenize(query)
        results = [
            SearchResult(chunk, self._score(terms, doc))
            for chunk, doc in zip(self._chunks, self._docs, strict=True)
        ]
        results = [r for r in results if r.score > 0]
        results.sort(key=lambda r: r.score, reverse=True)
        return results[:k]

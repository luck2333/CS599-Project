from typing import Iterable, List

from .models import KnowledgeItem, RetrievalResult


def tokenize(text: str) -> List[str]:
    cleaned = text.replace("，", " ").replace("。", " ").replace("？", " ")
    return [token.strip().lower() for token in cleaned.split() if token.strip()]


def score_item(query: str, item: KnowledgeItem) -> int:
    score = 0
    for keyword in item.keywords:
        if keyword in query:
            score += 3
    if item.topic in query:
        score += 5
    for token in tokenize(query):
        if token and token in item.content.lower():
            score += 1
    return score


def retrieve(query: str, items: Iterable[KnowledgeItem], top_k: int = 3) -> List[RetrievalResult]:
    scored = [RetrievalResult(item=item, score=score_item(query, item)) for item in items]
    scored.sort(key=lambda result: result.score, reverse=True)
    return [result for result in scored[:top_k] if result.score > 0]

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class KnowledgeItem:
    title: str
    topic: str
    content: str
    keywords: List[str]


@dataclass
class RetrievalResult:
    item: KnowledgeItem
    score: int


@dataclass
class Ticket:
    ticket_id: str
    department: str
    priority: str
    sla: str
    topic: str
    description: str


@dataclass
class AgentRequest:
    session_id: str
    query: str


@dataclass
class AgentResponse:
    intent: str
    topic: str
    answer: str
    citations: List[str] = field(default_factory=list)
    actions: List[str] = field(default_factory=list)
    ticket: Optional[Ticket] = None
    trace: List[str] = field(default_factory=list)

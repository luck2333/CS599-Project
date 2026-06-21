from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class SessionState:
    last_topic: Optional[str] = None
    last_intent: Optional[str] = None
    recent_queries: List[str] = field(default_factory=list)
    created_ticket_ids: List[str] = field(default_factory=list)


class InMemorySessionStore:
    def __init__(self) -> None:
        self._sessions: Dict[str, SessionState] = {}

    def get(self, session_id: str) -> SessionState:
        if session_id not in self._sessions:
            self._sessions[session_id] = SessionState()
        return self._sessions[session_id]

    def save(self, session_id: str, state: SessionState) -> None:
        self._sessions[session_id] = state

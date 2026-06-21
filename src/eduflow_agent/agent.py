from typing import List, Tuple

from .knowledge_base import KNOWLEDGE_BASE
from .memory import InMemorySessionStore
from .models import AgentRequest, AgentResponse, RetrievalResult
from .retriever import retrieve
from .tools import create_ticket, get_service_sla, list_required_materials, search_policy


class AcademicAffairsAgent:
    def __init__(self, store: InMemorySessionStore | None = None) -> None:
        self.store = store or InMemorySessionStore()

    def handle(self, request: AgentRequest) -> AgentResponse:
        state = self.store.get(request.session_id)
        trace: List[str] = ["load_session"]

        intent, topic = self._classify(request.query, state.last_topic)
        trace.append(f"classify:{intent}:{topic}")

        retrieved = retrieve(request.query, KNOWLEDGE_BASE)
        trace.append(f"retrieve:{len(retrieved)}")

        answer, actions, ticket = self._plan_and_respond(request.query, intent, topic, retrieved)
        trace.append("respond")

        state.last_topic = topic
        state.last_intent = intent
        state.recent_queries.append(request.query)
        if ticket:
            state.created_ticket_ids.append(ticket.ticket_id)
        self.store.save(request.session_id, state)
        trace.append("save_session")

        return AgentResponse(
            intent=intent,
            topic=topic,
            answer=answer,
            citations=[result.item.title for result in retrieved],
            actions=actions,
            ticket=ticket,
            trace=trace,
        )

    def _classify(self, query: str, last_topic: str | None) -> Tuple[str, str]:
        if any(keyword in query for keyword in ["登录", "报错", "异常", "崩溃", "打不开", "显示错误"]):
            return "system_issue", "系统故障"
        if "选课" in query and any(keyword in query for keyword in ["冲突", "异常", "失败", "耽误", "截止"]):
            return "system_issue", "选课"
        if "成绩单" in query:
            return "faq", "成绩单"
        if "缓考" in query:
            return "procedure", "缓考"
        if "休学" in query or "复学" in query:
            return "procedure", "休学"
        if "选课" in query:
            return "procedure", "选课"
        if last_topic:
            return "follow_up", last_topic
        return "faq", "系统故障"

    def _plan_and_respond(
        self,
        query: str,
        intent: str,
        topic: str,
        retrieved: List[RetrievalResult],
    ) -> Tuple[str, List[str], object]:
        actions: List[str] = [search_policy(topic)]
        evidence = self._summarize_retrieval(retrieved)

        if intent == "system_issue":
            ticket = create_ticket(topic, query)
            actions.append("create_ticket")
            answer = (
                f"已识别为需要人工介入的“{topic}”问题。"
                f"{evidence}"
                f"建议先准备材料：{self._format_list(list_required_materials(topic))}。"
                f"系统已自动创建工单 {ticket.ticket_id}，处理部门为{ticket.department}，"
                f"优先级为 {ticket.priority}，预计 {ticket.sla}。"
            )
            return answer, actions, ticket

        materials = list_required_materials(topic)
        sla = get_service_sla(topic)
        actions.extend(["list_required_materials", "get_service_sla"])
        answer = (
            f"关于“{topic}”的问题，系统建议如下：{evidence}"
            f"需要准备的材料包括：{self._format_list(materials)}。"
            f"通常处理时效为 {sla}。"
        )
        return answer, actions, None

    def _summarize_retrieval(self, retrieved: List[RetrievalResult]) -> str:
        if not retrieved:
            return "当前知识库未找到完全匹配条目，以下建议基于默认服务规则。"
        top = retrieved[0].item
        return f"根据《{top.title}》，{top.content}"

    def _format_list(self, items: List[str]) -> str:
        return "；".join(items)

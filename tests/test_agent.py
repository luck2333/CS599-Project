import unittest

from src.eduflow_agent.agent import AcademicAffairsAgent
from src.eduflow_agent.models import AgentRequest


class AcademicAffairsAgentTest(unittest.TestCase):
    def setUp(self) -> None:
        self.agent = AcademicAffairsAgent()

    def test_faq_query_returns_answer_without_ticket(self) -> None:
        response = self.agent.handle(
            AgentRequest(session_id="s1", query="成绩单怎么下载，还需要盖章吗？")
        )
        self.assertEqual(response.intent, "faq")
        self.assertEqual(response.topic, "成绩单")
        self.assertIsNone(response.ticket)
        self.assertTrue(response.citations)
        self.assertIn("材料", response.answer)

    def test_system_issue_creates_ticket(self) -> None:
        response = self.agent.handle(
            AgentRequest(session_id="s2", query="我的选课系统一直冲突，已经影响今天选课了")
        )
        self.assertEqual(response.intent, "system_issue")
        self.assertIsNotNone(response.ticket)
        self.assertEqual(response.ticket.topic, "选课")
        self.assertIn("工单", response.answer)

    def test_follow_up_keeps_last_topic(self) -> None:
        self.agent.handle(AgentRequest(session_id="s3", query="缓考申请需要什么材料？"))
        response = self.agent.handle(AgentRequest(session_id="s3", query="大概多久能处理完？"))
        self.assertEqual(response.topic, "缓考")


if __name__ == "__main__":
    unittest.main()

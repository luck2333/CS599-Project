from datetime import datetime
from typing import Dict, List

from .models import Ticket


TOPIC_TO_MATERIALS: Dict[str, List[str]] = {
    "成绩单": ["学生证或身份证", "线上申请表", "如需盖章版则提供用途说明"],
    "缓考": ["缓考申请表", "医院证明或相关佐证材料", "辅导员或导师意见"],
    "休学": ["休学申请表", "家长知情说明", "学院审批意见", "相关证明材料"],
    "选课": ["课程冲突截图", "培养方案截图", "已选课程清单"],
    "系统故障": ["错误截图", "发生时间", "学号", "浏览器与设备信息"],
}

TOPIC_TO_SLA: Dict[str, str] = {
    "成绩单": "1-2 个工作日",
    "缓考": "3 个工作日内审核",
    "休学": "5 个工作日内完成学院与教务审批",
    "选课": "高峰期 4 小时内初步响应",
    "系统故障": "2 小时内受理，24 小时内给出处理结论",
}

TOPIC_TO_DEPARTMENT: Dict[str, str] = {
    "成绩单": "教务处学籍与成绩中心",
    "缓考": "教务处考试管理中心",
    "休学": "教务处学籍管理中心",
    "选课": "教务处选课中心",
    "系统故障": "信息化办公室与教务系统运维组",
}


def search_policy(topic: str) -> str:
    return f"已检索到与“{topic}”相关的制度与办事指南。"


def list_required_materials(topic: str) -> List[str]:
    return TOPIC_TO_MATERIALS.get(topic, ["学生基本身份信息", "问题说明"])


def get_service_sla(topic: str) -> str:
    return TOPIC_TO_SLA.get(topic, "1-3 个工作日")


def create_ticket(topic: str, description: str) -> Ticket:
    now = datetime.now()
    ticket_id = f"AF-{now:%Y%m%d-%H%M%S}"
    priority = "high" if topic in {"选课", "系统故障"} else "medium"
    return Ticket(
        ticket_id=ticket_id,
        department=TOPIC_TO_DEPARTMENT.get(topic, "教务处综合服务中心"),
        priority=priority,
        sla=get_service_sla(topic),
        topic=topic,
        description=description,
    )

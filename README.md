# EduFlow Agent

## 项目简介
EduFlow Agent 是一个面向高校教务系统的智能问答与工单分流代理，用于解决学生咨询响应慢、重复工单多、流程不透明的问题。

## 方向
方向二：企业级应用软件的 Agent 改造

## 技术栈
- AI IDE: Trae CN
- LLM: DeepSeek API / OpenAI API（设计目标），本仓库默认提供离线可运行的规则规划器
- Agent 模式: Function Calling 风格工具编排 + 状态机驱动多步骤处理
- 协议与集成: HTTP API 预留、环境变量配置
- 工程化: Python 3.10+, unittest, GitHub

## 项目背景
传统教务系统通常具备通知发布、成绩查询、选课管理等基础能力，但在“高频咨询 + 异常工单”场景下存在明显短板：

- 学生重复提问多，人工客服压力大
- 问题分流依赖人工经验，处理时效不稳定
- 业务规则分散在通知、FAQ、制度文件中，检索效率低
- 系统异常与流程问题无法形成统一闭环

本项目针对以上问题，对一个模拟高校教务平台进行 Agent 化改造，构建“知识检索 + 问题识别 + 工单创建 + 结果追踪”的智能闭环。

## 目录结构
```plain
.
├── docs/
│   ├── CS599_大作业报告.md
│   ├── architecture.md
│   └── assets/
│       └── README.md
├── src/
│   └── eduflow_agent/
│       ├── __init__.py
│       ├── agent.py
│       ├── config.py
│       ├── knowledge_base.py
│       ├── main.py
│       ├── memory.py
│       ├── models.py
│       ├── retriever.py
│       └── tools.py
├── tests/
│   └── test_agent.py
├── .gitignore
├── LICENSE
└── CS599 期末大作业要求.md
```

## 核心能力
1. 面向教务 FAQ 的知识检索与答案生成
2. 对登录异常、成绩争议、选课冲突等问题进行意图识别
3. 对需人工介入的问题自动创建工单并推荐处理部门
4. 保留对话记忆，支持多轮上下文追踪
5. 输出可审计的处理轨迹，便于演示和扩展

## 环境搭建
1. 创建虚拟环境
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

2. 安装依赖
```powershell
pip install -r requirements.txt
```

3. 配置环境变量
```powershell
$env:EDUFLOW_AGENT_NAME="EduFlow Agent"
$env:EDUFLOW_DEFAULT_DEPARTMENT="教务处综合服务中心"
```

4. 运行演示
```powershell
python -m src.eduflow_agent.main --query "我的选课系统一直报冲突，已经耽误两天了，怎么处理？"
```

5. 运行测试
```powershell
python -m unittest discover -s tests -v
```

## 改造前 vs 改造后
| 维度 | 改造前 | 改造后 |
| --- | --- | --- |
| 学生咨询入口 | 依赖电话、QQ群、人工窗口 | 统一由 Agent 首问首答 |
| 规则检索 | 学生自行翻通知、FAQ 分散 | Agent 检索知识库并引用答案 |
| 工单分派 | 由老师人工判断部门 | Agent 自动路由到对应处理部门 |
| 处理透明度 | 学生不知道进度 | 工单号、优先级、SLA 可追踪 |
| 数据沉淀 | 咨询记录难以复用 | 问答与工单结构化保存 |

## 项目状态
- [x] Proposal
- [x] MVP
- [x] Final

## 学术声明
- 报告与代码为本次课程作业专门撰写
- 若接入外部模型或参考开源框架，请在提交前补充引用说明
- 请勿在代码中硬编码真实 API Key

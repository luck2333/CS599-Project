# EduFlow Agent 架构说明

## 1. 架构目标
EduFlow Agent 用于对模拟高校教务系统进行智能化改造，目标是把“规则问答”与“异常工单处理”统一到一个 Agent 闭环中。

## 2. 总体架构

```mermaid
flowchart LR
    A[学生问题输入] --> B[会话状态管理]
    B --> C[意图识别]
    C --> D[知识检索]
    C --> E[工具选择]
    D --> F[答案生成]
    E --> G[工单创建/部门路由]
    F --> H[响应编排]
    G --> H
    H --> I[审计日志与后续跟踪]
```

## 3. 组件说明

### 3.1 会话状态管理
- 保存最近一次问题、命中的主题、已创建工单
- 为多轮对话提供上下文支持

### 3.2 意图识别器
- 判断问题属于 FAQ 查询、流程咨询、异常申诉还是系统故障
- 根据关键词和上下文决定是否升级为工单

### 3.3 知识检索器
- 从内置制度知识库中检索相关条目
- 返回命中文档标题、摘要和得分

### 3.4 工具层
- `search_policy`: 查询制度与办事指南
- `list_required_materials`: 返回办理材料
- `create_ticket`: 创建结构化工单
- `get_service_sla`: 返回处理时效

### 3.5 响应编排层
- 将知识答案、工单信息、SLA、下一步建议整合为最终回复
- 输出处理轨迹，便于课程演示

## 4. 典型交互流程

```mermaid
sequenceDiagram
    participant U as User
    participant A as Agent
    participant R as Retriever
    participant T as Tools

    U->>A: 提交问题
    A->>R: 检索相关制度
    R-->>A: 返回候选知识
    A->>A: 判断是否需要人工介入
    alt 仅需答疑
        A->>T: list_required_materials / get_service_sla
        T-->>A: 返回业务信息
        A-->>U: 输出答案与办理建议
    else 需要工单
        A->>T: create_ticket
        T-->>A: 返回工单号与路由部门
        A-->>U: 输出答案、工单号与时效
    end
```

## 5. 数据流设计

```plain
用户自然语言输入
    -> 结构化请求对象
    -> 检索结果列表
    -> 工具调用参数
    -> 结构化响应对象
    -> 最终可读答复
```

## 6. 可扩展点
- 将规则式意图识别替换为真实 LLM Planner
- 将静态知识库替换为向量数据库 + RAG
- 将内存会话替换为 Redis/PostgreSQL
- 接入 Web 前端、企业微信或钉钉消息入口
- 增加可观测性，如 Trace ID、工具耗时、失败重试

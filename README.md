# ai-agent-lab

> 从 Java 后端转向 AI Agent 应用开发的实践仓库。
> 目标不是复现 demo，而是做出**可评测、可部署、能讲清楚取舍**的 AI 应用。

[![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Ollama](https://img.shields.io/badge/Ollama-0.40-000000)](https://ollama.com/)
[![LangGraph](https://img.shields.io/badge/LangGraph-agent-1C3C3C)](https://langchain-ai.github.io/langgraph/)
[![License](https://img.shields.io/badge/license-MIT-green)](#license)

---

## 为什么有这个仓库

**代码属于客户，能力和成果无法沉淀成自己的作品**。

这个仓库用来装这类东西：从零写起、自己设计、能跑、有数据、能被人 review。

所有内容都基于**本地推理**（Ollama + RTX 4070 SUPER 12GB），不依赖任何付费 API，随时可以复现。

---

## 目标与验收标准

三个项目，每个都有可量化的验收线，不达标不算完成。

### 项目一：企业文档问答系统（RAG）

| 维度 | 验收标准 |
|---|---|
| 检索 | 自建 50 条评测集，Hit Rate ≥ 85%，MRR ≥ 0.7 |
| 生成 | 答案正确率 ≥ 80%（人工判定） |
| 拒答 | 问题无答案时能明确拒答，不编造 |
| 性能 | 单次响应 < 2s（本地 8B 模型） |
| 部署 | `docker compose up` 一条命令启动全套 |

### 项目二：多步骤 Agent

| 维度 | 验收标准 |
|---|---|
| 流程 | 4-6 个节点的完整任务流（文档审阅 / 工单处理） |
| 可靠性 | 工具失败可重试，状态持久化，中断可续跑 |
| 人在回路 | 关键步骤暂停等人工确认 |
| 成本 | 给出跑 1000 次的时间/成本/失败率估算 |

### 项目三：企业系统集成

| 维度 | 验收标准 |
|---|---|
| 桥接 | Spring AI 封装 RAG，暴露 REST 接口，可被现有 Java 系统调用 |
| 或 MCP | 实现 2 个 MCP Server，可在 Cursor / Claude Desktop 中调用 |

---

## 进度

> 每一步都有对应 commit，进度即提交历史。

- [ ] **Week 1** Python 基础（面向 Java 开发者，只学需要的）
- [ ] **Week 2** LLM 基础：token / 上下文 / 温度 / 幻觉
- [ ] **Week 3** 结构化输出：JSON Schema 约束抽取
- [ ] **Week 4** 工具调用：手写 Function Calling 循环
- [ ] **Week 5** 手写最小 RAG：切分 + embedding + 向量检索
- [ ] **Week 6** LangChain 重构 + Rerank
- [ ] **Week 7** 评测体系：50 条测试集 + Hit Rate / MRR ★
- [ ] **Week 8** LangGraph：State / Node / Edge
- [ ] **Week 9** 多步 Agent：持久化 + 人在回路 ★
- [ ] **Week 10** 记忆管理、成本统计、压测
- [ ] **Week 11** 可观测性：trace_id + 日志链路
- [ ] **Week 12** Docker 基础：镜像 / 容器 / 数据卷 / Dockerfile
- [ ] **Week 13** 容器化部署 + 开源发布
- [ ] **Week 14** Java 桥接（Spring AI Alibaba）或 MCP Server

---

## 技术栈

| 层次 | 选型 | 说明 |
|---|---|---|
| 推理 | **Ollama** + `qwen3:8b` | 本地推理，零 API 成本，数据不出本机 |
| 向量 | **bge-m3** + ChromaDB | 中文 embedding，嵌入式向量库免部署 |
| 编排 | **LangGraph** | 状态机式 Agent，支持分支与持久化 |
| 评测 | 自建脚本（Hit Rate / MRR） | 不依赖第三方框架，指标自己实现 |
| 后端 | Python 3.13 / 后续接 Spring Boot | 前期 Python，集成层回到 Java |
| 部署 | Docker + Compose | 一条命令起全套 |

**为什么不用云端 API**：企业场景最关心"数据不出内网"，本地部署本身就是可演示的能力。

---

## 目录结构

```
ai-agent-lab/
├── week01_python/        # Python 基础练习（面向 Java 开发者）
├── week02_llm/           # LLM 参数实验
├── week03_extract/       # 结构化输出：合同信息抽取
├── week04_tools/         # 工具调用：Function Calling 循环
├── rag/                  # 项目一：文档问答系统
│   ├── src/
│   ├── eval/             # 评测集与报告
│   └── README.md
├── agent/                # 项目二：多步骤 Agent
├── bridge/               # 项目三：Spring AI / MCP
└── docs/                 # 笔记与踩坑记录
```

---

## 快速开始

### 环境要求

- Windows 11 / macOS / Linux
- Python 3.11+
- [Ollama](https://ollama.com/download)（本地推理）
- 显存 ≥ 8GB（`qwen3:8b` Q4 约 5GB）

### 安装

```bash
# 1. 拉模型
ollama pull qwen3:8b
ollama pull bge-m3

# 2. 建虚拟环境
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # macOS / Linux

# 3. 装依赖
pip install -r requirements.txt
```

### 运行

```bash
# 示例：RAG 问答
python rag/src/main.py --query "退款流程是什么？"
```

> 各子项目有自己的 README，说明输入输出与验证方式。

---

## 说明

- 这是一个**个人学习与技术验证**仓库，不是生产级产品。
- 所有数据均为自造的脱敏样例，不含任何公司的真实数据或代码。
- 欢迎 issue 讨论技术选型与实现细节。

---

## License

MIT

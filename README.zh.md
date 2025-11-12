<div align="center">

# 🚀 Awesome MRAG Agent Works

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/lorisky1214/Awesome-MRAG-Agent-Works?style=social)](https://github.com/lorisky1214/Awesome-MRAG-Agent-Works)
[![GitHub forks](https://img.shields.io/github/forks/lorisky1214/Awesome-MRAG-Agent-Works?style=social)](https://github.com/lorisky1214/Awesome-MRAG-Agent-Works/fork)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

**[English](README.md) | 简体中文**

*多模态检索增强生成 Agent (Multimodal Retrieval-Augmented Generation Agent) 领域的前沿研究汇总*

[论文](#经典高引用工作-solid-works) • [工具](#开源项目与工具) • [教程](#实践教程) • [数据集](#重要数据集与基准) • [贡献](#如何贡献)

</div>

---

## 📈 仓库统计

```
📚 30+ 篇经典与最新论文  |  🛠️ 40+ 个开源项目  |  📊 15+ 个数据集与基准
💻 实战教程             |  📖 100+ 术语解释   |  🌍 多语言支持
```

## 💡 包含内容

本仓库是 MRAG Agent 领域的 **一站式资源中心**：

- 🎓 **经典论文**: 引用量 9,000+ 的奠基性工作 (RAG、ReAct、CLIP 等)
- 🔥 **最新研究**: 2024-2025 年 NeurIPS、ICLR、ACL、CVPR 论文
- 💻 **实用代码**: 完整教程和可运行示例
- 🛠️ **工具框架**: LangChain、LlamaIndex、DSPy 等
- 📊 **评估基准**: BEIR、MTEB、RAGBench 评估数据集
- 🎓 **学习路径**: 从入门到进阶研究者

## 📑 目录

- [什么是 MRAG Agent](#什么是-mrag-agent)
- [快速开始](#快速开始)
- [经典高引用工作 (Solid Works)](#经典高引用工作-solid-works)
- [最新前沿进展 (2024-2025)](#最新前沿进展-2024-2025)
- [研究方向分类](#研究方向分类)
- [重要数据集与基准](#重要数据集与基准)
- [开源项目与工具](#开源项目与工具)
- [学习路径建议](#学习路径建议)
- [实践教程](#实践教程)
- [相关资源](#相关资源)
- [如何贡献](#如何贡献)

## 🎯 什么是 MRAG Agent

**MRAG (Multimodal Retrieval-Augmented Generation)** 是结合了以下三个核心技术的前沿研究领域：

1. **多模态学习 (Multimodal Learning)**: 处理和融合文本、图像、视频等多种模态的信息
2. **检索增强生成 (Retrieval-Augmented Generation)**: 通过外部知识库检索相关信息，增强生成模型的准确性和可靠性
3. **智能体 (Agent)**: 具有自主规划、工具使用和动态决策能力的 AI 系统

MRAG Agent 的核心优势在于：
- ✅ 减少大模型的幻觉问题
- ✅ 提供可验证的信息来源
- ✅ 处理多模态复杂任务
- ✅ 动态规划和自适应检索策略

---

## 🚀 快速开始

### 新手入门

1. **了解基础概念** → 阅读 [什么是 MRAG Agent](#什么是-mrag-agent)
2. **查看经典论文** → 从 [RAG 原始论文](https://arxiv.org/abs/2005.11401) 开始
3. **动手实践** → 跟随 [基础 RAG 教程](tutorials/01-basic-rag.md)
4. **深入学习** → 查看 [学习路径建议](#学习路径建议)

### 研究者

- 📖 [2024-2025 年论文详细列表](docs/papers/2024-2025-papers.md)
- 🔬 [研究方向分类](#研究方向分类)
- 📊 [重要数据集与基准](#重要数据集与基准)

### 开发者

- 🛠️ [开源项目详细列表](docs/tools/open-source-projects.md)
- 💻 [实践教程和代码示例](#实践教程)
- 🔧 [RAG 框架选择指南](docs/tools/open-source-projects.md#使用建议)

### 相关资源

- 📚 [学习资源汇总](docs/learning-resources.md)
- 📖 [术语表（中英对照）](docs/terminology.md)
- 🤝 [贡献指南](CONTRIBUTING.md)

---

## 🏆 经典高引用工作 (Solid Works)

### RAG 基础工作

#### 1. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks
**📊 引用数**: 9,076 次 | **🏛️ 会议**: NeurIPS 2020

**作者**: Patrick Lewis, Ethan Perez, et al. (Meta AI)

**arXiv**: [2005.11401](https://arxiv.org/abs/2005.11401)

**核心贡献**:
- 首次提出 RAG 框架，结合参数化记忆（预训练模型）和非参数化记忆（外部知识库）
- 在知识密集型任务上显著优于纯生成式模型
- 生成内容更具体、多样且更符合事实

**为什么重要**: 这是 RAG 领域的奠基性工作，开创了检索增强生成的研究方向。

---

### Agent 与工具使用

#### 2. ReAct: Synergizing Reasoning and Acting in Language Models
**📊 引用数**: 4,442 次 | **🏛️ 会议**: ICLR 2023

**作者**: Shunyu Yao, Jeffrey Zhao, et al. (Princeton University & Google Research)

**arXiv**: [2210.03629](https://arxiv.org/abs/2210.03629) | **代码**: [GitHub](https://github.com/ysymyth/ReAct)

**核心贡献**:
- 提出推理（Reasoning）和行动（Acting）交织的范式
- 推理轨迹帮助模型进行规划、跟踪和异常处理
- 行动允许模型与外部环境交互获取额外信息
- 在 HotpotQA 和 Fever 上显著减少幻觉问题
- 在 ALFWorld 和 WebShop 上分别提升 34% 和 10% 成功率

**为什么重要**: ReAct 是 Agent 领域的里程碑工作，被广泛应用于 LangChain 等商业框架中。

---

#### 3. Toolformer: Language Models Can Teach Themselves to Use Tools
**📊 引用数**: 2,280 次（120 高影响力引用）| **🏛️ 会议**: NeurIPS 2023

**作者**: Timo Schick, Jane Dwivedi-Yu, et al. (Meta AI)

**arXiv**: [2302.04761](https://arxiv.org/abs/2302.04761)

**核心贡献**:
- 语言模型自监督学习使用工具（API）
- 仅需少量示例即可学会调用计算器、搜索引擎、翻译系统等工具
- 在保持语言建模能力的同时显著提升零样本性能
- 与更大规模模型性能相当

**为什么重要**: 开创了语言模型自主学习工具使用的研究方向。

---

### 多模态基础模型

#### 4. Learning Transferable Visual Models From Natural Language Supervision (CLIP)
**📊 引用数**: 17,000+ 次 | **🏛️ 会议**: ICML 2021

**作者**: Alec Radford, et al. (OpenAI)

**arXiv**: [2103.00020](https://arxiv.org/abs/2103.00020)

**核心贡献**:
- 使用 4 亿图文对进行对比学习
- 实现强大的零样本视觉分类能力
- 从自然语言监督中高效学习视觉概念

**为什么重要**: CLIP 是多模态学习的基石，为后续所有视觉-语言模型奠定了基础。

---

#### 5. Flamingo: a Visual Language Model for Few-Shot Learning
**📊 引用数**: 3,500+ 次 | **🏛️ 会议**: NeurIPS 2022

**作者**: Jean-Baptiste Alayrac, et al. (DeepMind)

**arXiv**: [2204.14198](https://arxiv.org/abs/2204.14198)

**核心贡献**:
- 首个大规模少样本多模态学习模型
- 在多个视觉问答任务上达到 SOTA
- 创新的交叉注意力机制融合视觉和语言信息

**为什么重要**: Flamingo 展示了如何构建强大的少样本多模态模型，影响了后续 GPT-4V、Gemini 等模型的设计。

---

#### 6. GPT-4 with Vision (GPT-4V)
**📅 发布时间**: 2023 年 9 月 | **🏢 机构**: OpenAI

**系统卡片**: [GPT-4V System Card](https://cdn.openai.com/papers/GPTV_System_Card.pdf)

**核心能力**:
- 理解图像、图表、流程图、数据表格
- 高级视觉推理和目标检测
- 读取和解释手写笔记
- 分析可视化数据

**为什么重要**: GPT-4V 是首个商业化的大规模多模态模型，展示了 MLLM 的实际应用价值。

---

## 🔥 最新前沿进展 (2024-2025)

### 综述论文 (Survey Papers)

#### A Survey of Multimodal Retrieval-Augmented Generation
**📅 日期**: 2025 年 4 月 | **arXiv**: [2504.08748](https://arxiv.org/abs/2504.08748)

**核心内容**:
- 全面梳理 MRAG 的发展历程和技术体系
- 分析 MRAG 在减少幻觉、增强可解释性方面的优势
- 在需要视觉和文本理解的场景中，MRAG 显著优于传统 RAG

---

#### Ask in Any Modality: A Comprehensive Survey
**📅 日期**: 2025 年 2 月 | **🏛️ 会议**: ACL 2025 Findings | **arXiv**: [2502.08826](https://arxiv.org/abs/2502.08826)

**代码/资源**: [GitHub - Multimodal-RAG-Survey](https://github.com/llm-lab-org/Multimodal-RAG-Survey)

**核心内容**:
- 涵盖跨模态问答的最新进展
- 提供完整的文献和代码资源汇总

---

### Agent 规划与自适应系统

#### CogPlanner: Unveiling the Potential of Agentic Multimodal RAG with Planning
**📅 日期**: 2025 年 1 月 | **arXiv**: [2501.15470](https://arxiv.org/abs/2501.15470)

**核心贡献**:
- 提出 **MRAG Planning** 任务
- **CogPlanner**: 受人类认知过程启发的即插即用框架
- 迭代式查询重构和检索策略确定
- 引入 **CogBench** 基准测试

**创新点**: 首次系统化地研究 MRAG 中的规划问题，将认知科学与 Agent 技术结合。

---

#### OmniSearch: Benchmarking MRAG with Dynamic VQA and Self-adaptive Planning Agent
**📅 日期**: 2024 年 11 月（2025 年 5 月更新）| **arXiv**: [2411.02937](https://arxiv.org/abs/2411.02937)

**核心贡献**:
- 首个自适应规划的多模态检索 Agent
- 动态将复杂多模态问题分解为子问题链
- 引入 **Dyn-VQA 数据集**：包含动态变化的问题

**创新点**: 模仿人类问题解决行为，实现真正的动态自适应检索。

---

#### E-Agent (Efficient Agent): Optimizing Planning for MRAG
**📅 日期**: 2025 年 8 月 | **arXiv**: [2508.08816](https://arxiv.org/abs/2508.08816)

**核心贡献**:
- **mRAG Planner**: 基于上下文推理动态编排多模态工具
- **一次性规划策略**: 高效检索同时最小化冗余工具调用
- **性能提升**: 比 SOTA 方法提升 13% 准确率，减少 37% 冗余搜索

**创新点**: 在保证准确性的同时大幅提升效率，适合实际部署。

---

### 设计空间与系统研究

#### mRAG: Elucidating the Design Space of Multi-modal RAG
**📅 日期**: 2025 年 8 月 | **arXiv**: [2505.24073](https://arxiv.org/abs/2505.24073)

**核心贡献**:
- 系统性研究 mRAG 流水线的每个关键阶段
- 深入分析检索阶段、重排序阶段和生成阶段的设计选择
- 提供 mRAG 系统设计的最佳实践指南

**创新点**: 首次全面剖析 mRAG 的设计空间，为构建高性能系统提供理论指导。

---

### 顶会论文精选 (按会议分类)

#### NeurIPS 2024

1. **RankRAG: Unifying Context Ranking with RAG in LLMs**
   - 统一上下文排序与检索增强生成
   - 优化 top-k 上下文选择的性能权衡

2. **RAGRAPH: A General Retrieval-Augmented Graph Learning Framework**
   - 将 RAG 扩展到图学习领域
   - 通用的图检索增强框架

3. **AVATAR: Optimizing LLM Agents for Tool Usage via Contrastive Reasoning**
   - 通过对比推理优化 Agent 工具使用
   - 提升工具选择准确性

---

#### ICLR 2024

1. **ToolLLM: Facilitating LLMs to Master Real-World APIs**
   - 使大语言模型掌握真实世界 API
   - 提供大规模 API 使用数据集和训练框架

2. **Ra-dit: Retrieval-Augmented Dual Instruction Tuning**
   - 双重指令微调的检索增强方法
   - 提升检索和生成的协同性

3. **Think-on-Graph: Deep Reasoning on Knowledge Graphs**
   - 在知识图谱上进行深度推理
   - 结合结构化知识和检索增强

---

#### ACL 2024

1. **MORE: Multi-modal Retrieval Augmented Generative Commonsense Reasoning**
   - 多模态检索增强的常识推理
   - 融合视觉和文本常识知识

2. **BeamAggR: Beam Aggregation Reasoning over Multi-source Knowledge**
   - 面向多跳问答的束聚合推理
   - 高效整合多源知识

3. **Chain-of-Verification: Reducing Hallucination in LLMs**
   - 验证链方法减少大模型幻觉
   - 自我验证和修正机制

---

#### CVPR 2024

1. **V*: Guided Visual Search as a Core Mechanism in Multimodal LLMs**
   - LLM 引导的视觉搜索机制
   - 处理高分辨率图像（平均 2246 × 1582 像素）
   - 引入 **VBench** 基准测试

2. **Retrieval-Augmented Embodied Agents**
   - 具身 Agent 的检索增强方法
   - 利用外部记忆增强语言模型在具身环境中的表现

3. **Multimodal Retrieval for Fashion Search**
   - 时尚搜索的多模态检索
   - Fashion 200K 数据集上 Recall@10 达到 71.4

---

#### EMNLP 2024

1. **Re-Invoke: Tool Invocation Rewriting for RAG**
   - 工具调用重写机制
   - 优化 Agent 与工具的交互

2. **SCIAGENT: Tool-Augmented Language Models for Scientific Reasoning**
   - 科学推理的工具增强语言模型
   - 专门针对科学领域的 Agent 系统

3. **RAR: Retrieval-Augmented Retrieval for Code Generation**
   - 代码生成的检索增强检索
   - 多级检索策略提升代码生成质量

4. **SEER: Self-aligned Evidence Extraction**
   - 自对齐的证据提取
   - 提高检索证据的相关性和准确性

5. **Open-RAG: Enhanced Retrieval Augmented Reasoning**
   - 开放式 RAG 推理增强
   - 更灵活的检索和推理结合

6. **TRACE: Constructing Knowledge-Grounded Reasoning Chains**
   - 构建基于知识的推理链
   - 可解释的多步推理过程

---

#### ICML 2024

1. **INTERS: Unlocking the Power of LLMs in Search with Instruction Tuning**
   - 通过指令微调释放大模型在搜索中的潜力
   - 改善检索和问答的端到端性能

---

### 2024 研究趋势

- **自适应检索**: 动态决定何时检索、检索什么
- **自我反思**: Agent 能够验证和修正自己的输出
- **多模态融合**: 更深层次的跨模态理解和生成
- **效率优化**: 减少冗余检索，提升推理速度
- **基准测试**: TREC 2024 RAG Track, Ragnarök 框架

---

## 🗂️ 研究方向分类

### 1. 检索方法 (Retrieval Methods)

#### 稠密检索 (Dense Retrieval)
- 基于 BERT、CLIP 等预训练模型的向量检索
- 双编码器架构（Bi-encoder）
- 对比学习训练方法

#### 稀疏检索 (Sparse Retrieval)
- BM25、TF-IDF 等传统方法
- 可解释性强，计算效率高

#### 混合检索 (Hybrid Retrieval)
- 结合稠密和稀疏检索的优势
- 加权融合或级联策略

#### 多模态检索 (Multimodal Retrieval)
- 跨模态检索（文本检索图像、图像检索文本）
- 视觉-语言联合嵌入空间

---

### 2. 重排序 (Re-ranking)

- **Cross-encoder 重排序**: 更精细的相关性评分
- **LLM-based 重排序**: 利用大模型理解能力
- **多阶段排序**: 粗排 → 精排 → 生成

---

### 3. Agent 规划 (Agent Planning)

#### 固定流水线 (Fixed Pipeline)
- 预定义的检索和生成流程
- 简单高效，但缺乏灵活性

#### 动态规划 (Dynamic Planning)
- ReAct、Tree of Thoughts、Graph of Thoughts
- 根据任务动态调整策略

#### 自适应规划 (Adaptive Planning)
- OmniSearch、CogPlanner、E-Agent
- 自主决定是否检索、检索次数、工具选择

---

### 4. 工具使用 (Tool Usage)

- **搜索引擎**: Google Search、Bing Search
- **计算器**: 数学运算
- **代码执行器**: Python、SQL
- **知识库**: Wikipedia、Wikidata
- **API 调用**: 天气、地图、翻译等
- **数据库查询**: 结构化数据检索

---

### 5. 多模态融合 (Multimodal Fusion)

#### 早期融合 (Early Fusion)
- 在输入层融合多模态特征
- 如 CLIP、ALIGN

#### 晚期融合 (Late Fusion)
- 在输出层融合多模态结果
- 投票、加权平均

#### 交叉注意力融合 (Cross-Attention Fusion)
- Flamingo、GPT-4V
- 深层交互和对齐

---

### 6. 评估与验证 (Evaluation & Verification)

- **事实性评估**: 检查生成内容是否符合事实
- **归因评估**: 验证信息来源的准确性
- **幻觉检测**: 识别模型的虚构内容
- **自我验证**: Chain-of-Verification、Self-Consistency

---

## 📊 重要数据集与基准

### 问答数据集

| 数据集 | 类型 | 规模 | 特点 |
|--------|------|------|------|
| **HotpotQA** | 多跳问答 | 113K 问题 | 需要跨多个文档推理 |
| **Natural Questions** | 开放域问答 | 307K 问题 | 来自 Google 搜索 |
| **MS MARCO** | 段落排序 | 1M 查询 | 大规模检索评估 |
| **SQuAD 2.0** | 阅读理解 | 150K 问题 | 包含无答案问题 |
| **TriviaQA** | 事实问答 | 95K 问题 | 来自 Trivia 网站 |

---

### 多模态数据集

| 数据集 | 类型 | 规模 | 特点 |
|--------|------|------|------|
| **VQA v2** | 视觉问答 | 1.1M 问题 | 标准视觉问答基准 |
| **GQA** | 场景图问答 | 22M 问题 | 结构化视觉推理 |
| **OKVQA** | 外部知识 VQA | 14K 问题 | 需要外部知识的视觉问答 |
| **Dyn-VQA** | 动态 VQA | - | 动态变化的多模态问题（2024） |
| **VBench** | 高分辨率 VQA | - | 高分辨率图像理解（2024） |
| **CogBench** | MRAG 规划 | - | 评估 MRAG 规划能力（2025） |

---

### 工具使用数据集

| 数据集 | 类型 | 规模 | 特点 |
|--------|------|------|------|
| **ALFWorld** | 具身环境 | 3,553 任务 | 文本交互的具身任务 |
| **WebShop** | 网页购物 | 12K 产品 | 真实电商环境交互 |
| **ToolBench** | API 使用 | 16K+ API | 真实 API 使用评估 |

---

## 🛠️ 开源项目与工具

### RAG 框架

1. **LangChain**
   - 网址: https://www.langchain.com/
   - 最流行的 LLM 应用开发框架
   - 支持 RAG、Agent、工具使用

2. **LlamaIndex**
   - 网址: https://www.llamaindex.ai/
   - 专注于数据索引和检索
   - 强大的多模态支持

3. **Haystack**
   - 网址: https://haystack.deepset.ai/
   - 端到端的 NLP 框架
   - 专业的检索和问答系统

---

### 向量数据库

1. **Milvus**
   - 开源向量数据库
   - 高性能、可扩展

2. **Pinecone**
   - 托管向量数据库服务
   - 易用性强

3. **Weaviate**
   - 开源向量搜索引擎
   - 支持多模态检索

4. **Qdrant**
   - 高性能向量数据库
   - Rust 实现

---

### 多模态模型

1. **Open Flamingo**
   - GitHub: https://github.com/mlfoundations/open_flamingo
   - Flamingo 的开源实现
   - 支持少样本多模态学习

2. **LLaVA (Large Language and Vision Assistant)**
   - 开源的视觉-语言模型
   - 强大的指令跟随能力

3. **MiniGPT-4**
   - 类 GPT-4V 的开源实现
   - 对齐视觉和语言能力

---

### Agent 框架

1. **AutoGPT**
   - 自主 AI Agent
   - 自动规划和执行任务

2. **BabyAGI**
   - 轻量级 Agent 框架
   - 任务驱动的自主系统

3. **AgentGPT**
   - 基于浏览器的 Agent 平台
   - 无需本地部署

---

## 🎓 学习路径建议

### 初学者路径

1. **基础知识**
   - 理解 Transformer 架构
   - 学习预训练语言模型（BERT、GPT）
   - 了解检索方法（BM25、向量检索）

2. **必读论文**
   - RAG 原始论文 (Lewis et al., 2020)
   - ReAct (Yao et al., 2022)
   - CLIP (Radford et al., 2021)

3. **动手实践**
   - 使用 LangChain 构建简单 RAG 应用
   - 尝试不同的向量数据库
   - 实现基础的 Agent 系统

---

### 进阶路径

1. **深入理解**
   - 多模态预训练方法
   - Agent 规划与推理
   - 工具使用与 API 调用

2. **前沿论文**
   - CogPlanner、OmniSearch、E-Agent
   - mRAG 设计空间研究
   - 最新顶会论文

3. **系统优化**
   - 检索效率优化
   - 重排序策略
   - 多模态融合方法

---

### 研究者路径

1. **研究方向选择**
   - Agent 规划与自适应
   - 多模态融合
   - 事实性与可信度
   - 效率与可扩展性

2. **创新点探索**
   - 阅读最新 arXiv 论文
   - 关注顶会 Workshop
   - 参与开源项目

3. **基准测试**
   - 在标准数据集上评估
   - 提出新的评估指标
   - 构建新的基准数据集

---

## 💻 实践教程

### 入门教程

#### 教程 1: 构建基础 RAG 系统
**难度**: ⭐ 初级 | **时长**: 30 分钟

从零开始构建一个简单的文档问答系统，学习 RAG 的核心概念和实现。

- 📖 [教程文档](tutorials/01-basic-rag.md)
- 💾 [完整代码](examples/basic_rag/)

**你将学到**:
- RAG 的工作原理和流程
- 文本分块和向量化
- 使用 LangChain 和 Chroma
- 检索和生成的实现

---

### 代码示例

所有示例代码都在 [`examples/`](examples/) 目录中：

| 示例 | 描述 | 难度 | 技术栈 |
|------|------|------|--------|
| [basic_rag](examples/basic_rag/) | 基础 RAG 系统 | ⭐ 初级 | LangChain, Chroma |
| 更多即将到来... | | | |

### 运行示例

```bash
# 克隆仓库
git clone https://github.com/lorisky1214/Awesome-MRAG-Agent-Works.git
cd Awesome-MRAG-Agent-Works

# 进入示例目录
cd examples/basic_rag

# 安装依赖
pip install -r requirements.txt

# 设置 API Key
export OPENAI_API_KEY="your-key"

# 运行示例
python basic_rag.py
```

---

## 📚 相关资源

### 综述论文

- [A Survey of Multimodal Retrieval-Augmented Generation (2025)](https://arxiv.org/abs/2504.08748)
- [Retrieval-Augmented Generation for AI-Generated Content: A Survey (2024)](https://arxiv.org/abs/2402.19473)
- [A Survey on RAG Meeting LLMs (KDD 2024)](https://dl.acm.org/doi/10.1145/3637528.3671470)

---

### GitHub 资源

#### 相关 Awesome Lists
- [Awesome-Multimodal-Large-Language-Models](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models) - 多模态大语言模型
- [LLM-Agents-Papers](https://github.com/AGI-Edgerunners/LLM-Agents-Papers) - LLM Agent 论文
- [LLMAgentPapers](https://github.com/zjunlp/LLMAgentPapers) - LLM Agent 必读论文
- [Awesome RAG Reasoning](https://github.com/DavidZWZ/Awesome-RAG-Reasoning) - RAG 推理
- [Awesome GraphRAG](https://github.com/DEEP-PolyU/Awesome-GraphRAG) - 基于图的 RAG
- [Multimodal RAG Survey](https://github.com/llm-lab-org/Multimodal-RAG-Survey) - 多模态 RAG 综述

#### 重要开源项目
- [LangChain](https://github.com/langchain-ai/langchain) - 最流行的 LLM 应用框架
- [LlamaIndex](https://github.com/run-llama/llama_index) - 数据索引和检索框架
- [DSPy](https://github.com/stanfordnlp/dspy) - Programming, not Prompting
- [Self-RAG](https://github.com/AkariAsai/self-rag) - 自适应检索和反思
- [ColBERT](https://github.com/stanford-futuredata/ColBERT) - 高效神经检索

更多开源项目详见: [开源项目详细列表](docs/tools/open-source-projects.md)

---

### 学术会议

- **NeurIPS** (Neural Information Processing Systems)
- **ICML** (International Conference on Machine Learning)
- **ICLR** (International Conference on Learning Representations)
- **ACL** (Association for Computational Linguistics)
- **CVPR** (Conference on Computer Vision and Pattern Recognition)
- **EMNLP** (Empirical Methods in Natural Language Processing)
- **ECCV** (European Conference on Computer Vision)

---

### 相关 Workshop

- [ECCV 2024 Workshop on Multimodal Agents](https://multimodalagents.github.io/)
- [CVPR 2024 Tutorial on Multimodal LLMs](https://mllm2024.github.io/CVPR2024/)
- [ICCV 2025 Workshop on Multimodal Representation and Retrieval](https://mrr-workshop.github.io/)

---

## 🤝 如何贡献

我们热烈欢迎各种形式的贡献！无论是添加论文、改进文档，还是提出建议，你的贡献都将帮助社区成长。

### 贡献方式

#### 1. 添加论文
使用我们的 [论文添加模板](.github/ISSUE_TEMPLATE/add-paper.md) 提交 Issue，或直接创建 Pull Request。

**标准**:
- ✅ 发表在顶会/顶刊（NeurIPS, ICML, ICLR, ACL, CVPR 等）
- ✅ 或是高引用的 arXiv 论文（100+ 引用）
- ✅ 与 MRAG Agent 领域直接相关
- ✅ 提供完整信息（标题、作者、链接、核心贡献）

#### 2. 添加资源
发现了好用的工具、框架或数据集？使用 [资源添加模板](.github/ISSUE_TEMPLATE/add-resource.md)。

**标准**:
- ✅ 开源项目需活跃维护
- ✅ 有完善的文档
- ✅ 相关性强且质量高

#### 3. 报告问题
发现错误、失效链接或不准确信息？使用 [Bug 报告模板](.github/ISSUE_TEMPLATE/bug-report.md)。

#### 4. 提出建议
有改进想法？使用 [功能请求模板](.github/ISSUE_TEMPLATE/feature-request.md)。

#### 5. 提问
遇到技术问题？使用 [提问模板](.github/ISSUE_TEMPLATE/question.md)。

### Pull Request 流程

```bash
# 1. Fork 并克隆仓库
git clone https://github.com/YOUR_USERNAME/Awesome-MRAG-Agent-Works.git
cd Awesome-MRAG-Agent-Works

# 2. 创建新分支
git checkout -b add-awesome-paper

# 3. 进行修改
# 编辑相关文件...

# 4. 提交更改
git add .
git commit -m "Add: [Paper] Awesome MRAG Paper"

# 5. 推送到你的 Fork
git push origin add-awesome-paper

# 6. 在 GitHub 上创建 Pull Request
```

### 贡献指南

详细的贡献规范请查看 [CONTRIBUTING.md](CONTRIBUTING.md)。

### 贡献者

感谢所有为本项目做出贡献的研究者和开发者！

<!-- 贡献者列表将自动生成 -->

---

## 📄 许可证

本项目采用 [MIT License](LICENSE)

---

## 🌟 Star History

如果这个仓库对您有帮助，请给我们一个 Star！

---

## 📮 联系方式

如有问题或建议，请通过以下方式联系：

- 提交 Issue
- 发起 Discussion

---

**最后更新时间**: 2025-11-12

**维护者**: @lorisky1214

---

**声明**: 本仓库仅用于学术交流和研究目的。所有论文版权归原作者所有。

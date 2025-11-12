# MRAG Agent 术语表

本文档提供 MRAG Agent 领域的中英文术语对照和详细解释。

## 🔤 核心概念

### A

**Agent / 智能体 / 代理**
- 能够感知环境、自主决策并执行动作的 AI 系统
- 具有规划、推理、学习能力
- 例: ReAct Agent, LangChain Agent

**Attention Mechanism / 注意力机制**
- 让模型关注输入中最相关的部分
- 类型: Self-Attention, Cross-Attention, Multi-Head Attention
- 是 Transformer 的核心组件

**API (Application Programming Interface) / 应用程序接口**
- Agent 可以调用的外部服务或工具
- 例: 搜索 API、天气 API、计算 API

---

### B

**BM25 (Best Matching 25)**
- 经典的稀疏检索算法
- 基于词频和文档频率计算相关性
- 常作为检索系统的 baseline

**BERT (Bidirectional Encoder Representations from Transformers)**
- 双向 Transformer 编码器
- 通过掩码语言模型预训练
- 开创了预训练-微调范式

---

### C

**Chain-of-Thought (CoT) / 思维链**
- 让模型逐步展示推理过程
- 提高复杂推理任务的准确性
- 论文: [Chain-of-Thought Prompting](https://arxiv.org/abs/2201.11903)

**CLIP (Contrastive Language-Image Pre-training) / 对比语言-图像预训练**
- OpenAI 的视觉-语言模型
- 使用对比学习连接图像和文本
- 强大的零样本能力
- 论文: [Learning Transferable Visual Models](https://arxiv.org/abs/2103.00020)

**Cross-Attention / 交叉注意力**
- 在两个不同序列之间计算注意力
- 常用于多模态融合
- 例: Flamingo 的 Perceiver Resampler

**Cross-Encoder / 交叉编码器**
- 将查询和文档一起编码
- 更精确但计算成本高
- 常用于重排序阶段

---

### D

**Dense Retrieval / 稠密检索**
- 使用深度学习将查询和文档映射到向量空间
- 通过向量相似度检索
- 例: DPR, ANCE, ColBERT

**DPR (Dense Passage Retrieval) / 稠密段落检索**
- 使用双编码器结构
- 查询编码器 + 文档编码器
- 论文: [Dense Passage Retrieval](https://arxiv.org/abs/2004.04906)

---

### E

**Embeddings / 嵌入向量**
- 将离散对象（词、句子、图像）映射到连续向量空间
- 捕捉语义相似性
- 类型: Word Embeddings, Sentence Embeddings, Image Embeddings

**Emergent Abilities / 涌现能力**
- 大模型在规模增大后突然出现的新能力
- 例: In-Context Learning, Chain-of-Thought
- 论文: [Emergent Abilities of Large Language Models](https://arxiv.org/abs/2206.07682)

---

### F

**Faiss (Facebook AI Similarity Search)**
- Meta 开源的向量检索库
- 支持大规模高效检索
- 链接: https://github.com/facebookresearch/faiss

**Few-Shot Learning / 少样本学习**
- 从少量示例中学习
- LLM 的重要能力
- 例: GPT-3 的 Few-Shot Prompting

**Fine-Tuning / 微调**
- 在预训练模型基础上针对特定任务训练
- 常用方法: Full Fine-Tuning, LoRA, P-Tuning

**Flamingo**
- DeepMind 的视觉-语言模型
- 强大的少样本多模态学习能力
- 论文: [Flamingo: a Visual Language Model](https://arxiv.org/abs/2204.14198)

---

### G

**Generative AI / 生成式 AI**
- 能够生成新内容的 AI 系统
- 例: 文本生成（GPT）、图像生成（DALL-E）

**GPT (Generative Pre-trained Transformer) / 生成式预训练 Transformer**
- OpenAI 的自回归语言模型系列
- GPT-3, GPT-4, GPT-4V
- 基于 Transformer 解码器

**Grounding / 基础化 / 接地**
- 将模型输出与真实世界事实连接
- RAG 通过检索实现 grounding
- 减少幻觉的关键方法

---

### H

**Hallucination / 幻觉**
- 模型生成的与事实不符的内容
- RAG 的主要目标是减少幻觉
- 类型: 事实性幻觉、逻辑幻觉

**Hybrid Retrieval / 混合检索**
- 结合稠密检索和稀疏检索
- 通常效果优于单一方法
- 例: BM25 + Dense Retrieval

---

### I

**In-Context Learning (ICL) / 上下文学习**
- 通过提示中的示例学习，无需参数更新
- LLM 的重要能力
- 论文: [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165)

**Instruction Tuning / 指令微调**
- 通过指令-回答对训练模型遵循指令
- 提高模型的可控性和有用性
- 例: InstructGPT, Flan-T5

---

### K

**Knowledge Graph / 知识图谱**
- 结构化的知识表示
- 实体和关系的图结构
- 例: Wikidata, DBpedia

---

### L

**LangChain**
- 流行的 LLM 应用开发框架
- 支持 RAG、Agent、工具使用
- 链接: https://www.langchain.com/

**Large Language Model (LLM) / 大语言模型**
- 参数量巨大的语言模型
- 通常指 1B+ 参数
- 例: GPT-3/4, Claude, LLaMA

**LLaVA (Large Language and Vision Assistant)**
- 开源的视觉-语言模型
- 通过指令微调实现多模态理解
- 论文: [Visual Instruction Tuning](https://arxiv.org/abs/2304.08485)

**LlamaIndex**
- 专注于数据索引和检索的框架
- 原名 GPT Index
- 链接: https://www.llamaindex.ai/

**LoRA (Low-Rank Adaptation) / 低秩适应**
- 高效的模型微调方法
- 只训练少量参数
- 论文: [LoRA](https://arxiv.org/abs/2106.09685)

---

### M

**MLLM (Multimodal Large Language Model) / 多模态大语言模型**
- 能够处理多种模态（文本、图像、音频等）的大模型
- 例: GPT-4V, Gemini, LLaVA

**MRAG (Multimodal Retrieval-Augmented Generation) / 多模态检索增强生成**
- 结合多模态学习、RAG 和 Agent 的系统
- 本仓库的核心主题

**Multi-Head Attention / 多头注意力**
- Transformer 的核心机制
- 多个注意力头并行计算
- 捕捉不同方面的关系

---

### P

**Prompt / 提示 / 提示词**
- 给语言模型的输入文本
- 设计好的 prompt 能显著提升模型表现
- 相关领域: Prompt Engineering

**Prompt Engineering / 提示工程**
- 设计和优化 prompt 的技术
- 包括: Few-Shot, Chain-of-Thought, ReAct 等

**Pre-training / 预训练**
- 在大规模数据上训练模型学习通用知识
- 之后可以针对特定任务微调
- 例: BERT 预训练, GPT 预训练

---

### R

**RAG (Retrieval-Augmented Generation) / 检索增强生成**
- 结合检索系统和生成模型
- 从外部知识库检索相关信息辅助生成
- 论文: [Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401)

**ReAct (Reasoning + Acting) / 推理与行动**
- 推理和行动交织的 Agent 范式
- 推理轨迹引导行动，行动结果辅助推理
- 论文: [ReAct: Synergizing Reasoning and Acting](https://arxiv.org/abs/2210.03629)

**Reranking / 重排序**
- 对检索结果进行精细排序
- 通常使用 Cross-Encoder
- 提高最终选择的文档质量

**Retrieval / 检索**
- 从大规模文档库中找到相关信息
- 方法: 稀疏检索、稠密检索、混合检索

**Retriever / 检索器**
- 执行检索任务的组件
- 例: BM25 Retriever, Dense Retriever

---

### S

**Self-Attention / 自注意力**
- 在同一序列内部计算注意力
- Transformer 的核心机制
- 捕捉序列内部的依赖关系

**Semantic Search / 语义搜索**
- 基于语义相似度的搜索
- 而非简单的关键词匹配
- 通常使用向量检索实现

**Sparse Retrieval / 稀疏检索**
- 基于词汇匹配的传统检索方法
- 例: BM25, TF-IDF
- 优点: 可解释性强、计算效率高

---

### T

**TF-IDF (Term Frequency-Inverse Document Frequency) / 词频-逆文档频率**
- 经典的文本表示方法
- 衡量词对文档的重要性
- 常用于稀疏检索

**Tool Use / 工具使用**
- Agent 调用外部工具的能力
- 工具类型: 搜索、计算、代码执行、API
- 论文: [Toolformer](https://arxiv.org/abs/2302.04761)

**Toolformer**
- 自主学习使用工具的语言模型
- 无需大量标注数据
- 论文: [Toolformer](https://arxiv.org/abs/2302.04761)

**Transformer**
- 基于自注意力的神经网络架构
- 现代 NLP 和多模态模型的基础
- 论文: [Attention Is All You Need](https://arxiv.org/abs/1706.03762)

**Tree of Thoughts (ToT) / 思维树**
- 探索多个推理路径的方法
- 比 Chain-of-Thought 更系统
- 论文: [Tree of Thoughts](https://arxiv.org/abs/2305.10601)

---

### V

**Vector Database / 向量数据库**
- 专门存储和检索向量的数据库
- 支持高效的相似度搜索
- 例: Milvus, Pinecone, Weaviate, Qdrant

**Vision-Language Model / 视觉-语言模型**
- 同时理解图像和文本的模型
- 例: CLIP, BLIP, Flamingo

**VQA (Visual Question Answering) / 视觉问答**
- 根据图像回答问题的任务
- 需要视觉理解和推理能力
- 数据集: VQA v2, GQA, OKVQA

---

### Z

**Zero-Shot Learning / 零样本学习**
- 无需训练样例直接执行任务
- LLM 和 CLIP 的重要能力
- 通过预训练知识泛化到新任务

---

## 📊 缩写词汇表

| 缩写 | 全称 | 中文 |
|------|------|------|
| AI | Artificial Intelligence | 人工智能 |
| API | Application Programming Interface | 应用程序接口 |
| BERT | Bidirectional Encoder Representations from Transformers | 双向 Transformer 编码器表示 |
| CLIP | Contrastive Language-Image Pre-training | 对比语言-图像预训练 |
| CoT | Chain-of-Thought | 思维链 |
| CV | Computer Vision | 计算机视觉 |
| DPR | Dense Passage Retrieval | 稠密段落检索 |
| GNN | Graph Neural Network | 图神经网络 |
| GPT | Generative Pre-trained Transformer | 生成式预训练 Transformer |
| ICL | In-Context Learning | 上下文学习 |
| LLM | Large Language Model | 大语言模型 |
| LoRA | Low-Rank Adaptation | 低秩适应 |
| MLLM | Multimodal Large Language Model | 多模态大语言模型 |
| MRAG | Multimodal Retrieval-Augmented Generation | 多模态检索增强生成 |
| NLP | Natural Language Processing | 自然语言处理 |
| QA | Question Answering | 问答 |
| RAG | Retrieval-Augmented Generation | 检索增强生成 |
| ReAct | Reasoning and Acting | 推理与行动 |
| RLHF | Reinforcement Learning from Human Feedback | 基于人类反馈的强化学习 |
| ToT | Tree of Thoughts | 思维树 |
| VQA | Visual Question Answering | 视觉问答 |

---

## 🎯 重要会议与期刊

### 人工智能与机器学习

| 缩写 | 全称 | 类型 |
|------|------|------|
| NeurIPS | Neural Information Processing Systems | 顶会 |
| ICML | International Conference on Machine Learning | 顶会 |
| ICLR | International Conference on Learning Representations | 顶会 |
| AAAI | Association for the Advancement of Artificial Intelligence | 顶会 |
| IJCAI | International Joint Conference on Artificial Intelligence | 顶会 |
| JMLR | Journal of Machine Learning Research | 顶刊 |

### 自然语言处理

| 缩写 | 全称 | 类型 |
|------|------|------|
| ACL | Association for Computational Linguistics | 顶会 |
| EMNLP | Empirical Methods in Natural Language Processing | 顶会 |
| NAACL | North American Chapter of the ACL | 顶会 |
| COLING | International Conference on Computational Linguistics | 顶会 |
| TACL | Transactions of the ACL | 顶刊 |

### 计算机视觉

| 缩写 | 全称 | 类型 |
|------|------|------|
| CVPR | Conference on Computer Vision and Pattern Recognition | 顶会 |
| ICCV | International Conference on Computer Vision | 顶会 |
| ECCV | European Conference on Computer Vision | 顶会 |
| TPAMI | IEEE Transactions on Pattern Analysis and Machine Intelligence | 顶刊 |

### 数据挖掘与信息检索

| 缩写 | 全称 | 类型 |
|------|------|------|
| KDD | Knowledge Discovery and Data Mining | 顶会 |
| SIGIR | Special Interest Group on Information Retrieval | 顶会 |
| WWW | The Web Conference | 顶会 |
| WSDM | Web Search and Data Mining | 顶会 |

---

## 📚 常用数据集

| 缩写 | 全称 | 任务 |
|------|------|------|
| SQuAD | Stanford Question Answering Dataset | 阅读理解 |
| MS MARCO | Microsoft MAchine Reading COmprehension | 检索和问答 |
| VQA | Visual Question Answering | 视觉问答 |
| COCO | Common Objects in Context | 图像理解 |
| ImageNet | - | 图像分类 |

---

## 🔧 常用工具与框架

| 名称 | 类型 | 用途 |
|------|------|------|
| PyTorch | 深度学习框架 | 模型训练 |
| TensorFlow | 深度学习框架 | 模型训练 |
| Hugging Face Transformers | 模型库 | 预训练模型 |
| LangChain | 应用框架 | LLM 应用开发 |
| LlamaIndex | 应用框架 | 数据索引和检索 |
| Faiss | 向量检索库 | 相似度搜索 |
| Milvus | 向量数据库 | 向量存储和检索 |

---

## 💬 常见概念解释

### 什么是"基础模型"（Foundation Model）？

基础模型是指在大规模数据上预训练的通用模型，可以适配多种下游任务。特点：
- 规模大（参数量、数据量）
- 通用性强
- 需要适配才能用于特定任务
- 例: GPT-3, BERT, CLIP

---

### RAG 和 Fine-tuning 有什么区别？

**RAG**:
- 不改变模型参数
- 通过检索外部知识增强
- 容易更新知识
- 可解释性强

**Fine-tuning**:
- 更新模型参数
- 将知识注入模型内部
- 更新知识需要重新训练
- 性能可能更好

**最佳实践**: 结合使用，用 Fine-tuning 适配领域，用 RAG 提供最新信息

---

### 什么是"涌现能力"（Emergent Abilities）？

当模型规模增大到一定程度，突然出现的新能力，例如：
- In-Context Learning: 从示例中学习
- Chain-of-Thought: 逐步推理
- Code Generation: 代码生成

这些能力在小模型上几乎不存在，大模型上表现显著。

---

### Dense Retrieval 和 Sparse Retrieval 的区别？

**Sparse Retrieval**:
- 基于词汇匹配（BM25, TF-IDF）
- 高维稀疏向量
- 可解释性强
- 效率高

**Dense Retrieval**:
- 基于语义相似度（DPR, ANCE）
- 低维稠密向量
- 捕捉语义信息
- 需要训练

**混合检索**: 结合两者优势，通常效果最好

---

### 什么是 Cross-Attention 和 Self-Attention？

**Self-Attention**:
- 在同一序列内部计算注意力
- 用于捕捉序列内部的依赖关系
- 例: Transformer 的编码器和解码器

**Cross-Attention**:
- 在两个不同序列之间计算注意力
- 用于融合不同模态或不同来源的信息
- 例: Transformer 解码器中的 encoder-decoder attention, Flamingo 的视觉-语言融合

---

## 🌟 相关领域

### 相关但不同的概念

**RAG vs. Fine-tuning**
- 见上面的解释

**Agent vs. Chatbot**
- Chatbot: 对话系统，主要是回答问题
- Agent: 能够使用工具、执行动作、完成任务的系统

**Multimodal Learning vs. Cross-Modal Learning**
- Multimodal: 处理多种模态
- Cross-Modal: 跨模态检索和转换（如图生文、文生图）

**Retrieval vs. Generation**
- Retrieval: 从已有内容中查找
- Generation: 创造新内容
- RAG: 两者结合

---

## 📖 推荐阅读

想深入了解某个术语，推荐阅读相应的论文和文档。主 README 中有详细的论文列表。

---

**持续更新中...**

如发现术语遗漏或解释不准确，欢迎提交 PR 或 Issue！

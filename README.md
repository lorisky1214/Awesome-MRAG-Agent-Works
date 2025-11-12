<div align="center">

# 🚀 Awesome MRAG Agent Works

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/lorisky1214/Awesome-MRAG-Agent-Works?style=social)](https://github.com/lorisky1214/Awesome-MRAG-Agent-Works)
[![GitHub forks](https://img.shields.io/github/forks/lorisky1214/Awesome-MRAG-Agent-Works?style=social)](https://github.com/lorisky1214/Awesome-MRAG-Agent-Works/fork)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

**English | [简体中文](README.zh.md)**

*A curated collection of cutting-edge research on Multimodal Retrieval-Augmented Generation (MRAG) Agents*

[Papers](#classic-high-citation-works) • [Tools](#open-source-projects--tools) • [Tutorials](#practical-tutorials) • [Datasets](#important-datasets--benchmarks) • [Contributing](#how-to-contribute)

</div>

---

## 📈 Repository Stats

```
📚 30+ Classic & Latest Papers  |  🛠️ 40+ Open Source Projects  |  📊 15+ Datasets & Benchmarks
💻 Hands-on Tutorials           |  📖 100+ Terminology Explained |  🌍 Multilingual Support
```

## 💡 What's Inside

This repository is your **one-stop resource** for everything related to MRAG Agents:

- 🎓 **Classic Papers**: Foundational works with 9,000+ citations (RAG, ReAct, CLIP, etc.)
- 🔥 **Latest Research**: 2024-2025 papers from NeurIPS, ICLR, ACL, CVPR
- 💻 **Practical Code**: Complete tutorials and runnable examples
- 🛠️ **Tools & Frameworks**: LangChain, LlamaIndex, DSPy, and more
- 📊 **Benchmarks**: BEIR, MTEB, RAGBench evaluation datasets
- 🎓 **Learning Paths**: From beginner to advanced researcher

## 📑 Table of Contents

- [What is MRAG Agent](#what-is-mrag-agent)
- [Quick Start](#quick-start)
- [Classic High-Citation Works](#classic-high-citation-works)
- [Latest Advances (2024-2025)](#latest-advances-2024-2025)
- [Research Directions](#research-directions)
- [Important Datasets & Benchmarks](#important-datasets--benchmarks)
- [Open Source Projects & Tools](#open-source-projects--tools)
- [Learning Path](#learning-path)
- [Practical Tutorials](#practical-tutorials)
- [Related Resources](#related-resources)
- [How to Contribute](#how-to-contribute)

## 🎯 What is MRAG Agent

**MRAG (Multimodal Retrieval-Augmented Generation)** is a cutting-edge research field that combines three core technologies:

1. **Multimodal Learning**: Processing and fusing information from multiple modalities including text, images, and videos
2. **Retrieval-Augmented Generation (RAG)**: Enhancing generation quality and reliability by retrieving relevant information from external knowledge bases
3. **Agent**: AI systems with autonomous planning, tool usage, and dynamic decision-making capabilities

Core advantages of MRAG Agents:
- ✅ Reduces hallucinations in large language models
- ✅ Provides verifiable information sources
- ✅ Handles complex multimodal tasks
- ✅ Enables dynamic planning and adaptive retrieval strategies

---

## 🚀 Quick Start

<table>
<tr>
<td width="33%" valign="top">

### 👶 For Beginners

**Start Learning in 4 Steps:**

1. 📖 Read [What is MRAG Agent](#what-is-mrag-agent)
2. 📚 Explore [Classic Papers](#classic-high-citation-works)
3. 💻 Try [Basic Tutorial](tutorials/01-basic-rag.md)
4. 🎓 Follow [Learning Path](#learning-path)

**Resources:**
- [Terminology Guide](docs/terminology.md)
- [Learning Resources](docs/learning-resources.md)

</td>
<td width="33%" valign="top">

### 🔬 For Researchers

**Latest Research:**

- 📄 [2024-2025 Papers](docs/papers/2024-2025-papers.md)
- 🔥 [Top Conference Papers](#latest-advances-2024-2025)
- 📊 [Datasets & Benchmarks](#important-datasets--benchmarks)
- 🎯 [Research Directions](#research-directions)

**Quick Links:**
- [Survey Papers](#survey-papers)
- [CogPlanner](https://arxiv.org/abs/2501.15470), [OmniSearch](https://arxiv.org/abs/2411.02937)

</td>
<td width="33%" valign="top">

### 💻 For Developers

**Build & Deploy:**

- 🛠️ [Framework Comparison](docs/tools/open-source-projects.md)
- 📦 [Code Examples](examples/)
- 🔧 [Tool Selection Guide](docs/tools/open-source-projects.md#使用建议)
- ⚡ [Quick Start Tutorial](#practical-tutorials)

**Popular Frameworks:**
- [LangChain](https://github.com/langchain-ai/langchain)
- [LlamaIndex](https://github.com/run-llama/llama_index)

</td>
</tr>
</table>

---

## 🏆 Classic High-Citation Works

> 💎 **Total Citations: 35,000+** across foundational papers

### RAG Foundation

#### 1. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks
**📊 Citations**: 9,076 | **🏛️ Conference**: NeurIPS 2020 | **⭐ Impact**: Foundation of RAG

**Authors**: Patrick Lewis, Ethan Perez, et al. (Meta AI)

**arXiv**: [2005.11401](https://arxiv.org/abs/2005.11401)

**Key Contributions**:
- First proposal of the RAG framework, combining parametric memory (pre-trained models) and non-parametric memory (external knowledge bases)
- Significantly outperforms pure generative models on knowledge-intensive tasks
- Generates more specific, diverse, and factual content

**Why Important**: This is the foundational work in RAG, pioneering the research direction of retrieval-augmented generation.

---

### Agent & Tool Usage

#### 2. ReAct: Synergizing Reasoning and Acting in Language Models
**📊 Citations**: 4,442 | **🏛️ Conference**: ICLR 2023

**Authors**: Shunyu Yao, Jeffrey Zhao, et al. (Princeton University & Google Research)

**arXiv**: [2210.03629](https://arxiv.org/abs/2210.03629) | **Code**: [GitHub](https://github.com/ysymyth/ReAct)

**Key Contributions**:
- Proposes the interleaved paradigm of Reasoning and Acting
- Reasoning traces help models with planning, tracking, and exception handling
- Actions allow models to interact with external environments for additional information
- Significantly reduces hallucinations on HotpotQA and Fever
- Achieves 34% and 10% success rate improvements on ALFWorld and WebShop respectively

**Why Important**: ReAct is a milestone in the Agent field, widely adopted in commercial frameworks like LangChain.

---

#### 3. Toolformer: Language Models Can Teach Themselves to Use Tools
**📊 Citations**: 2,280 (120 highly influential) | **🏛️ Conference**: NeurIPS 2023

**Authors**: Timo Schick, Jane Dwivedi-Yu, et al. (Meta AI)

**arXiv**: [2302.04761](https://arxiv.org/abs/2302.04761)

**Key Contributions**:
- Language models self-supervised learning to use tools (APIs)
- Learn to call calculators, search engines, translation systems with minimal examples
- Significantly improves zero-shot performance while maintaining language modeling capabilities
- Achieves performance comparable to larger models

**Why Important**: Pioneers the research direction of autonomous tool learning in language models.

---

### Multimodal Foundation Models

#### 4. Learning Transferable Visual Models From Natural Language Supervision (CLIP)
**📊 Citations**: 17,000+ | **🏛️ Conference**: ICML 2021

**Authors**: Alec Radford, et al. (OpenAI)

**arXiv**: [2103.00020](https://arxiv.org/abs/2103.00020)

**Key Contributions**:
- Contrastive learning on 400 million image-text pairs
- Achieves powerful zero-shot visual classification capabilities
- Efficiently learns visual concepts from natural language supervision

**Why Important**: CLIP is the cornerstone of multimodal learning, laying the foundation for all subsequent vision-language models.

---

#### 5. Flamingo: a Visual Language Model for Few-Shot Learning
**📊 Citations**: 3,500+ | **🏛️ Conference**: NeurIPS 2022

**Authors**: Jean-Baptiste Alayrac, et al. (DeepMind)

**arXiv**: [2204.14198](https://arxiv.org/abs/2204.14198)

**Key Contributions**:
- First large-scale few-shot multimodal learning model
- Achieves SOTA on multiple visual QA tasks
- Innovative cross-attention mechanism for fusing visual and language information

**Why Important**: Flamingo demonstrates how to build powerful few-shot multimodal models, influencing the design of subsequent models like GPT-4V and Gemini.

---

#### 6. GPT-4 with Vision (GPT-4V)
**📅 Release**: September 2023 | **🏢 Organization**: OpenAI

**System Card**: [GPT-4V System Card](https://cdn.openai.com/papers/GPTV_System_Card.pdf)

**Core Capabilities**:
- Understanding images, charts, flowcharts, data tables
- Advanced visual reasoning and object detection
- Reading and interpreting handwritten notes
- Analyzing visualized data

**Why Important**: GPT-4V is the first commercialized large-scale multimodal model, demonstrating the practical value of MLLMs.

---

## 🔥 Latest Advances (2024-2025)

> 🆕 **Fresh from the Press**: Latest papers from top conferences

<details open>
<summary><b>⭐ Featured Papers (Click to collapse)</b></summary>

### Survey Papers

#### A Survey of Multimodal Retrieval-Augmented Generation
**📅 Date**: April 2025 | **arXiv**: [2504.08748](https://arxiv.org/abs/2504.08748)

**Core Content**:
- Comprehensive review of MRAG development and technical systems
- Analysis of MRAG advantages in reducing hallucinations and enhancing interpretability
- MRAG significantly outperforms traditional RAG in scenarios requiring both visual and textual understanding

---

#### Ask in Any Modality: A Comprehensive Survey
**📅 Date**: February 2025 | **🏛️ Conference**: ACL 2025 Findings | **arXiv**: [2502.08826](https://arxiv.org/abs/2502.08826)

**Code/Resources**: [GitHub - Multimodal-RAG-Survey](https://github.com/llm-lab-org/Multimodal-RAG-Survey)

**Core Content**:
- Covers latest advances in cross-modal QA
- Provides complete literature and code resource compilation

---

### Agent Planning & Adaptive Systems

#### CogPlanner: Unveiling the Potential of Agentic Multimodal RAG with Planning
**📅 Date**: January 2025 | **arXiv**: [2501.15470](https://arxiv.org/abs/2501.15470)

**Key Contributions**:
- Proposes **MRAG Planning** task
- **CogPlanner**: Plug-and-play framework inspired by human cognitive processes
- Iterative query reformulation and retrieval strategy determination
- Introduces **CogBench** benchmark

**Innovation**: First systematic study of planning in MRAG, combining cognitive science with Agent technology.

---

#### OmniSearch: Benchmarking MRAG with Dynamic VQA and Self-adaptive Planning Agent
**📅 Date**: November 2024 (Updated May 2025) | **arXiv**: [2411.02937](https://arxiv.org/abs/2411.02937)

**Key Contributions**:
- First self-adaptive planning multimodal retrieval Agent
- Dynamically decomposes complex multimodal questions into sub-question chains
- Introduces **Dyn-VQA dataset**: Contains dynamically changing questions

**Innovation**: Emulates human problem-solving behavior to achieve truly dynamic adaptive retrieval.

---

#### E-Agent (Efficient Agent): Optimizing Planning Capability for MRAG
**📅 Date**: August 2025 | **arXiv**: [2508.08816](https://arxiv.org/abs/2508.08816)

**Key Contributions**:
- **mRAG Planner**: Dynamically orchestrates multimodal tools based on contextual reasoning
- **One-time planning strategy**: Efficient retrieval while minimizing redundant tool invocations
- **Performance**: 13% accuracy improvement over SOTA, 37% reduction in redundant searches

**Innovation**: Dramatically improves efficiency while maintaining accuracy, suitable for production deployment.

---

### System Research & Design Space

#### mRAG: Elucidating the Design Space of Multi-modal RAG
**📅 Date**: August 2025 | **arXiv**: [2505.24073](https://arxiv.org/abs/2505.24073)

**Key Contributions**:
- Systematic study of each critical stage in the mRAG pipeline
- In-depth analysis of design choices in retrieval, re-ranking, and generation stages
- Provides best practices for mRAG system design

**Innovation**: First comprehensive dissection of mRAG design space, providing theoretical guidance for building high-performance systems.

---

For detailed paper list with author information and code repositories, see: [2024-2025 Papers Detailed List](docs/papers/2024-2025-papers.md)

</details>

---

## 🗂️ Research Directions

### 1. Retrieval Methods

**Dense Retrieval**: Vector retrieval based on pre-trained models (BERT, CLIP)
**Sparse Retrieval**: Traditional methods (BM25, TF-IDF)
**Hybrid Retrieval**: Combines advantages of both approaches
**Multimodal Retrieval**: Cross-modal and joint embedding spaces

### 2. Re-ranking

Cross-encoder, LLM-based re-ranking, multi-stage ranking

### 3. Agent Planning

**Fixed Pipeline**: Simple and efficient
**Dynamic Planning**: ReAct, Tree of Thoughts
**Adaptive Planning**: OmniSearch, CogPlanner, E-Agent

### 4. Tool Usage

Search engines, calculators, code executors, knowledge bases, API calls

### 5. Multimodal Fusion

Early fusion, late fusion, cross-attention fusion

### 6. Evaluation & Verification

Factuality, attribution, hallucination detection, self-verification

For detailed taxonomy, see: [Research Directions Classification](README.zh.md#研究方向分类)

---

## 📊 Important Datasets & Benchmarks

### Question Answering

- **HotpotQA**: Multi-hop QA (113K questions)
- **Natural Questions**: Open-domain QA (307K questions)
- **MS MARCO**: Large-scale retrieval (1M queries)

### Multimodal

- **VQA v2**: Visual QA (1.1M questions)
- **GQA**: Scene graph QA (22M questions)
- **Dyn-VQA**: Dynamic multimodal questions (2024)
- **VBench**: High-resolution image understanding (2024)
- **CogBench**: MRAG planning evaluation (2025)

### Evaluation Benchmarks

- **BEIR**: 17 datasets for retrieval evaluation
- **MTEB**: 58 datasets, 112 languages
- **RAGBench**: 100K examples for RAG systems (2024)

---

## 🛠️ Open Source Projects & Tools

### RAG Frameworks

| Framework | Stars | Features |
|-----------|-------|----------|
| [LangChain](https://github.com/langchain-ai/langchain) | 90K+ | Most popular LLM framework |
| [LlamaIndex](https://github.com/run-llama/llama_index) | 35K+ | Data indexing & retrieval |
| [Haystack](https://github.com/deepset-ai/haystack) | 16K+ | Production-ready QA |
| [DSPy](https://github.com/stanfordnlp/dspy) | 18K+ | Programming, not prompting |
| [Self-RAG](https://github.com/AkariAsai/self-rag) | 1.5K+ | Adaptive retrieval |

### Vector Databases

| Database | Type | Features |
|----------|------|----------|
| [Milvus](https://github.com/milvus-io/milvus) | Open-source | Billion-scale vectors |
| [Faiss](https://github.com/facebookresearch/faiss) | Library | Meta AI, ultra-fast |
| [Weaviate](https://github.com/weaviate/weaviate) | Open-source | Multimodal native |
| [Qdrant](https://github.com/qdrant/qdrant) | Open-source | Rust, high-performance |
| [Chroma](https://github.com/chroma-core/chroma) | Embedded | AI-native, simple |

### Multimodal Models

- **LLaVA** (20K+ stars): Visual instruction tuning
- **Qwen-VL** (5K+ stars): Multilingual vision-language
- **MiniGPT-4** (25K+ stars): GPT-4V-like capabilities

For complete list with detailed information: [Open Source Projects Detailed List](docs/tools/open-source-projects.md)

---

## 🎓 Learning Path

### Beginner → Intermediate → Advanced

**Level 0**: Prerequisites (ML basics, deep learning)
**Level 1**: Transformer & pre-trained models
**Level 2**: RAG fundamentals
**Level 3**: Multimodal learning
**Level 4**: Agent & tool usage
**Level 5**: MRAG Agent

### Recommended Reading Order

1. Start with [RAG original paper](https://arxiv.org/abs/2005.11401)
2. Learn [ReAct](https://arxiv.org/abs/2210.03629) for Agent basics
3. Understand [CLIP](https://arxiv.org/abs/2103.00020) for multimodal
4. Dive into [latest MRAG papers](#latest-advances-2024-2025)

For detailed learning resources: [Learning Resources Guide](docs/learning-resources.md)

---

## 💻 Practical Tutorials

### Tutorial 1: Building a Basic RAG System
**Difficulty**: ⭐ Beginner | **Duration**: 30 minutes

Build a document QA system from scratch and learn RAG fundamentals.

- 📖 [Tutorial Documentation](tutorials/01-basic-rag.md)
- 💾 [Complete Code](examples/basic_rag/)

**What You'll Learn**:
- RAG workflow and architecture
- Text chunking and vectorization
- Using LangChain and Chroma
- Retrieval and generation

---

### Running Examples

```bash
# Clone repository
git clone https://github.com/lorisky1214/Awesome-MRAG-Agent-Works.git
cd Awesome-MRAG-Agent-Works

# Navigate to example
cd examples/basic_rag

# Install dependencies
pip install -r requirements.txt

# Set API key
export OPENAI_API_KEY="your-key"

# Run
python basic_rag.py
```

---

## 📚 Related Resources

### Survey Papers

- [A Survey of Multimodal RAG (2025)](https://arxiv.org/abs/2504.08748)
- [RAG for AI-Generated Content Survey (2024)](https://arxiv.org/abs/2402.19473)
- [RAG Meeting LLMs Survey (KDD 2024)](https://dl.acm.org/doi/10.1145/3637528.3671470)

### Awesome Lists

- [Awesome-Multimodal-LLMs](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models)
- [LLM-Agents-Papers](https://github.com/AGI-Edgerunners/LLM-Agents-Papers)
- [LLMAgentPapers](https://github.com/zjunlp/LLMAgentPapers)
- [Awesome RAG Reasoning](https://github.com/DavidZWZ/Awesome-RAG-Reasoning)
- [Awesome GraphRAG](https://github.com/DEEP-PolyU/Awesome-GraphRAG)

### Academic Conferences

**AI/ML**: NeurIPS, ICML, ICLR, AAAI
**NLP**: ACL, EMNLP, NAACL
**CV**: CVPR, ICCV, ECCV

---

## 🤝 How to Contribute

We warmly welcome contributions! Help us build the best MRAG Agent resource hub.

### Ways to Contribute

- 📝 **Add Papers**: [Paper Template](.github/ISSUE_TEMPLATE/add-paper.md)
- 🛠️ **Add Resources**: [Resource Template](.github/ISSUE_TEMPLATE/add-resource.md)
- 🐛 **Report Issues**: [Bug Report](.github/ISSUE_TEMPLATE/bug-report.md)
- 💡 **Suggest Features**: [Feature Request](.github/ISSUE_TEMPLATE/feature-request.md)
- ❓ **Ask Questions**: [Question Template](.github/ISSUE_TEMPLATE/question.md)

### Quick Start

```bash
# Fork and clone
git clone https://github.com/YOUR_USERNAME/Awesome-MRAG-Agent-Works.git

# Create branch
git checkout -b add-awesome-paper

# Make changes and commit
git add .
git commit -m "Add: [Paper] Awesome MRAG Paper"

# Push and create PR
git push origin add-awesome-paper
```

For detailed guidelines: [CONTRIBUTING.md](CONTRIBUTING.md)

---

## 📄 License

This project is licensed under the [MIT License](LICENSE)

---

## 🌟 Star History

If you find this repository helpful, please give us a star!

[![Star History Chart](https://api.star-history.com/svg?repos=lorisky1214/Awesome-MRAG-Agent-Works&type=Date)](https://star-history.com/#lorisky1214/Awesome-MRAG-Agent-Works&Date)

---

## 📮 Contact

For questions or suggestions:

- 💬 [Submit an Issue](https://github.com/lorisky1214/Awesome-MRAG-Agent-Works/issues)
- 🗨️ [Start a Discussion](https://github.com/lorisky1214/Awesome-MRAG-Agent-Works/discussions)

---

**Last Updated**: 2025-11-12

**Maintainer**: [@lorisky1214](https://github.com/lorisky1214)

---

**Disclaimer**: This repository is for academic exchange and research purposes only. All paper copyrights belong to the original authors.

# 教程 1: 构建基础 RAG 系统

本教程将带你从零开始构建一个基础的 RAG（Retrieval-Augmented Generation）系统。

## 📚 学习目标

完成本教程后，你将能够：
- 理解 RAG 的工作原理
- 使用 LangChain 构建简单的文档问答系统
- 了解文本分块、向量化和检索的过程
- 实现基本的 RAG pipeline

## 🛠️ 环境准备

### 安装依赖

```bash
pip install langchain langchain-community langchain-openai
pip install chromadb
pip install tiktoken
pip install openai
```

### 设置 API Key

```python
import os
os.environ["OPENAI_API_KEY"] = "your-api-key-here"
```

或者创建 `.env` 文件：
```
OPENAI_API_KEY=your-api-key-here
```

## 📖 RAG 基础概念

### RAG 的工作流程

```
1. 文档准备
   ↓
2. 文本分块 (Chunking)
   ↓
3. 向量化 (Embedding)
   ↓
4. 存储到向量数据库
   ↓
5. 用户提问
   ↓
6. 检索相关文档
   ↓
7. 生成答案
```

### 为什么需要 RAG？

**问题**: 大语言模型的局限
- 知识截止日期限制
- 可能产生幻觉（虚构事实）
- 无法访问私有数据

**解决方案**: RAG
- 从外部知识库检索相关信息
- 基于检索到的事实生成答案
- 可以追溯信息来源

## 💻 实践：构建文档问答系统

### 步骤 1: 准备文档

首先，创建一些示例文档：

```python
# documents.py

documents = [
    """
    MRAG (Multimodal Retrieval-Augmented Generation) 是结合了多模态学习、
    检索增强和智能体技术的前沿研究领域。它能够处理文本、图像、视频等
    多种模态的信息，通过检索外部知识库来增强生成质量。
    """,

    """
    RAG 的核心优势包括：减少大模型的幻觉问题、提供可验证的信息来源、
    处理多模态复杂任务、实现动态规划和自适应检索策略。相比于纯生成式模型，
    RAG 在知识密集型任务上表现更好。
    """,

    """
    常见的 RAG 框架包括 LangChain、LlamaIndex 和 Haystack。这些框架
    提供了完整的工具链，从文档加载、文本分块、向量化到检索和生成，
    大大简化了 RAG 系统的开发流程。
    """,

    """
    向量数据库是 RAG 系统的重要组件。流行的向量数据库包括 Milvus、
    Pinecone、Weaviate、Qdrant 和 Chroma。它们能够高效地存储和
    检索大规模的向量数据，支持相似度搜索。
    """
]
```

### 步骤 2: 完整的 RAG 系统

```python
# basic_rag.py

from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import RetrievalQA
from langchain_core.documents import Document

# 1. 准备文档
documents_text = [
    """
    MRAG (Multimodal Retrieval-Augmented Generation) 是结合了多模态学习、
    检索增强和智能体技术的前沿研究领域。它能够处理文本、图像、视频等
    多种模态的信息，通过检索外部知识库来增强生成质量。
    """,
    """
    RAG 的核心优势包括：减少大模型的幻觉问题、提供可验证的信息来源、
    处理多模态复杂任务、实现动态规划和自适应检索策略。相比于纯生成式模型，
    RAG 在知识密集型任务上表现更好。
    """,
    """
    常见的 RAG 框架包括 LangChain、LlamaIndex 和 Haystack。这些框架
    提供了完整的工具链，从文档加载、文本分块、向量化到检索和生成，
    大大简化了 RAG 系统的开发流程。
    """,
    """
    向量数据库是 RAG 系统的重要组件。流行的向量数据库包括 Milvus、
    Pinecone、Weaviate、Qdrant 和 Chroma。它们能够高效地存储和
    检索大规模的向量数据，支持相似度搜索。
    """
]

# 转换为 Document 对象
documents = [Document(page_content=text) for text in documents_text]

# 2. 文本分块（对于短文档可以跳过）
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50,
    length_function=len,
)
texts = text_splitter.split_documents(documents)

print(f"分块后的文档数量: {len(texts)}")

# 3. 创建嵌入模型
embeddings = OpenAIEmbeddings()

# 4. 创建向量数据库并存储文档
vectorstore = Chroma.from_documents(
    documents=texts,
    embedding=embeddings,
    persist_directory="./chroma_db"  # 持久化存储
)

print("向量数据库创建完成！")

# 5. 创建检索器
retriever = vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}  # 返回最相关的 3 个文档
)

# 6. 创建 LLM
llm = ChatOpenAI(
    model_name="gpt-3.5-turbo",
    temperature=0  # 降低温度以获得更确定的答案
)

# 7. 创建 RAG 链
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",  # 将所有检索到的文档一起传给 LLM
    retriever=retriever,
    return_source_documents=True,  # 返回源文档
    verbose=True
)

# 8. 测试问答
def ask_question(question):
    print(f"\n问题: {question}")
    print("-" * 80)

    result = qa_chain.invoke({"query": question})

    print(f"\n答案: {result['result']}")
    print("\n来源文档:")
    for i, doc in enumerate(result['source_documents'], 1):
        print(f"\n文档 {i}:")
        print(doc.page_content[:200] + "...")

# 测试几个问题
if __name__ == "__main__":
    questions = [
        "什么是 MRAG？",
        "RAG 有哪些优势？",
        "有哪些常见的 RAG 框架？",
        "向量数据库的作用是什么？"
    ]

    for q in questions:
        ask_question(q)
        print("\n" + "="*80 + "\n")
```

### 步骤 3: 运行系统

```bash
python basic_rag.py
```

预期输出：
```
分块后的文档数量: 4
向量数据库创建完成！

问题: 什么是 MRAG？
--------------------------------------------------------------------------------

答案: MRAG (Multimodal Retrieval-Augmented Generation) 是结合了多模态学习、
检索增强和智能体技术的前沿研究领域，能够处理文本、图像、视频等多种模态的信息。

来源文档:
文档 1:
MRAG (Multimodal Retrieval-Augmented Generation) 是结合了多模态学习、
检索增强和智能体技术的前沿研究领域...
```

## 🔍 代码详解

### 文本分块 (Text Splitting)

```python
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,        # 每个块的最大字符数
    chunk_overlap=50,      # 块之间的重叠字符数
    length_function=len,   # 用于计算长度的函数
)
```

**为什么需要分块？**
- LLM 有输入长度限制
- 小块更容易匹配查询
- 提高检索精度

**chunk_overlap 的作用**：
- 避免重要信息被截断
- 保持上下文连贯性

### 嵌入模型 (Embeddings)

```python
embeddings = OpenAIEmbeddings()
```

嵌入模型将文本转换为向量（一串数字），语义相似的文本会得到相似的向量。

**常用嵌入模型**:
- OpenAI: `text-embedding-ada-002`, `text-embedding-3-small`
- 开源: `sentence-transformers`, `bge-*`, `gte-*`

### 检索器配置

```python
retriever = vectorstore.as_retriever(
    search_type="similarity",  # 相似度搜索
    search_kwargs={"k": 3}     # 返回 top-3 结果
)
```

**search_type 选项**:
- `"similarity"`: 余弦相似度
- `"mmr"`: 最大边际相关性（平衡相关性和多样性）
- `"similarity_score_threshold"`: 设置相似度阈值

### Chain Type

```python
chain_type="stuff"
```

**不同的 chain_type**:
- `"stuff"`: 将所有文档一起传给 LLM（最简单，适合短文档）
- `"map_reduce"`: 分别处理每个文档，然后合并结果（适合长文档）
- `"refine"`: 迭代式改进答案
- `"map_rerank"`: 对每个文档生成答案并排序

## 📈 进阶优化

### 1. 使用本地嵌入模型

```python
from langchain_community.embeddings import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-zh-v1.5",  # 中文嵌入模型
    model_kwargs={'device': 'cpu'},
    encode_kwargs={'normalize_embeddings': True}
)
```

### 2. 添加元数据

```python
from langchain_core.documents import Document

documents = [
    Document(
        page_content="文档内容...",
        metadata={"source": "doc1.pdf", "page": 1}
    ),
    # ...
]
```

### 3. 自定义 Prompt

```python
from langchain.prompts import PromptTemplate

template = """
使用以下上下文回答问题。如果不知道答案，请说"我不知道"，不要编造答案。

上下文: {context}

问题: {question}

答案:"""

PROMPT = PromptTemplate(
    template=template,
    input_variables=["context", "question"]
)

qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=retriever,
    chain_type_kwargs={"prompt": PROMPT}
)
```

### 4. 添加对话历史

```python
from langchain.chains import ConversationalRetrievalChain

qa_chain = ConversationalRetrievalChain.from_llm(
    llm=llm,
    retriever=retriever,
    return_source_documents=True
)

# 使用
chat_history = []
query = "什么是 MRAG？"
result = qa_chain({"question": query, "chat_history": chat_history})

chat_history.append((query, result["answer"]))

# 后续问题会考虑历史
query2 = "它有什么优势？"
result2 = qa_chain({"question": query2, "chat_history": chat_history})
```

## 🎯 实战练习

### 练习 1: 加载 PDF 文档

```python
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("your_document.pdf")
documents = loader.load()

# 然后按照上面的流程进行分块、向量化和检索
```

### 练习 2: 加载网页内容

```python
from langchain_community.document_loaders import WebBaseLoader

loader = WebBaseLoader("https://example.com")
documents = loader.load()
```

### 练习 3: 评估检索质量

```python
# 测试检索器
query = "什么是 MRAG？"
retrieved_docs = retriever.get_relevant_documents(query)

for i, doc in enumerate(retrieved_docs):
    print(f"\n文档 {i+1} 相关性:")
    print(doc.page_content[:200])
```

### 练习 4: 实现混合检索

```python
from langchain.retrievers import EnsembleRetriever
from langchain_community.retrievers import BM25Retriever

# BM25 检索器（基于关键词）
bm25_retriever = BM25Retriever.from_documents(documents)
bm25_retriever.k = 3

# 向量检索器
vector_retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# 混合检索器
ensemble_retriever = EnsembleRetriever(
    retrievers=[bm25_retriever, vector_retriever],
    weights=[0.5, 0.5]  # 各占 50%
)
```

## 🐛 常见问题

### Q1: 为什么检索不到相关文档？

**可能原因**:
1. 文档分块不合理（太大或太小）
2. 嵌入模型不适合你的领域
3. 查询和文档的表达方式差异太大

**解决方案**:
- 尝试不同的 chunk_size
- 使用领域特定的嵌入模型
- 改写查询（Query Rewriting）

### Q2: 生成的答案不准确？

**可能原因**:
1. 检索到的文档不相关
2. LLM 没有严格基于上下文回答
3. Prompt 设计不够清晰

**解决方案**:
- 增加检索文档数量（k 值）
- 使用更强的 LLM（如 GPT-4）
- 优化 Prompt，强调基于上下文

### Q3: 速度太慢？

**优化方案**:
- 使用本地嵌入模型
- 减少检索文档数量
- 使用更快的向量数据库
- 启用缓存

## 📚 延伸阅读

- [LangChain 官方文档](https://python.langchain.com/docs/get_started/introduction)
- [RAG 原始论文](https://arxiv.org/abs/2005.11401)
- [文本分块最佳实践](https://www.pinecone.io/learn/chunking-strategies/)
- [向量数据库对比](https://www.evidentlyai.com/blog/rag-benchmarks)

## 🎓 总结

本教程中，你学习了：
- ✅ RAG 的基本原理和工作流程
- ✅ 使用 LangChain 构建简单的 RAG 系统
- ✅ 文本分块、向量化和检索的实现
- ✅ 不同配置选项的含义和选择

**下一步**:
- 教程 2: 多模态 RAG 系统
- 教程 3: 实现 Self-RAG（自适应检索）
- 教程 4: 构建 RAG Agent

---

完整代码可以在 `examples/basic_rag/` 目录中找到。

# 基础 RAG 系统示例

这个示例展示了如何使用 LangChain 构建一个简单的文档问答系统。

## 功能特性

- ✅ 文档加载和处理
- ✅ 文本分块（Text Chunking）
- ✅ 向量化和存储
- ✅ 语义检索
- ✅ 基于检索的问答
- ✅ 源文档追溯

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 设置 API Key

```bash
export OPENAI_API_KEY="your-openai-api-key"
```

### 3. 运行示例

```bash
python basic_rag.py
```

## 项目结构

```
basic_rag/
├── basic_rag.py          # 主程序
├── requirements.txt      # 依赖列表
├── README.md            # 说明文档
└── chroma_db/           # 向量数据库（运行后生成）
```

## 代码说明

### 核心组件

1. **文档准备** (`create_sample_documents`)
   - 创建示例文档
   - 转换为 LangChain Document 对象

2. **RAG 系统设置** (`setup_rag_system`)
   - 文本分块
   - 向量化
   - 创建向量数据库
   - 构建检索器和问答链

3. **问答功能** (`ask_question`)
   - 执行检索和生成
   - 显示答案和来源

### 关键参数

```python
# 文本分块
chunk_size=500          # 每个块的大小
chunk_overlap=50        # 块之间的重叠

# 检索
search_type="similarity"  # 相似度搜索
k=3                      # 返回 top-3 文档

# 生成
temperature=0            # 更确定的答案
chain_type="stuff"       # 将所有文档一起传给 LLM
```

## 使用本地嵌入模型

如果想避免使用 OpenAI API，可以使用本地嵌入模型：

```python
from langchain_community.embeddings import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-zh-v1.5",
    model_kwargs={'device': 'cpu'},
    encode_kwargs={'normalize_embeddings': True}
)
```

需要额外安装：
```bash
pip install sentence-transformers
```

## 示例输出

```
初始化 RAG 系统...
--------------------------------------------------------------------------------
✓ 创建了 5 个示例文档
✓ 分块后的文档数量: 5
✓ 向量数据库创建完成！


开始问答测试...
================================================================================

================================================================================
问题: 什么是 MRAG？
================================================================================

答案:
MRAG (Multimodal Retrieval-Augmented Generation) 是结合了多模态学习、
检索增强和智能体技术的前沿研究领域。

来源文档 (共 3 个):

--- 文档 1 ---
MRAG (Multimodal Retrieval-Augmented Generation) 是结合了多模态学习、
检索增强和智能体技术的前沿研究领域...
```

## 扩展功能

### 1. 加载 PDF 文档

```python
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("document.pdf")
documents = loader.load()
```

### 2. 加载网页

```python
from langchain_community.document_loaders import WebBaseLoader

loader = WebBaseLoader("https://example.com")
documents = loader.load()
```

### 3. 自定义 Prompt

```python
from langchain.prompts import PromptTemplate

template = """
使用以下上下文回答问题。如果不知道答案，请说"我不知道"。

上下文: {context}
问题: {question}

答案:"""

PROMPT = PromptTemplate(
    template=template,
    input_variables=["context", "question"]
)
```

## 常见问题

**Q: 如何使用其他 LLM？**

A: 修改 LLM 初始化部分：
```python
# 使用 Claude
from langchain_anthropic import ChatAnthropic
llm = ChatAnthropic(model="claude-3-sonnet-20240229")

# 使用本地模型
from langchain_community.llms import Ollama
llm = Ollama(model="llama2")
```

**Q: 如何提高准确性？**

A: 可以尝试：
- 增加检索文档数量（k 值）
- 使用更好的嵌入模型
- 优化文本分块策略
- 改进 Prompt 设计
- 使用更强的 LLM

**Q: 如何部署到生产环境？**

A: 建议：
- 使用持久化的向量数据库（Milvus, Qdrant）
- 添加缓存机制
- 实现异步处理
- 添加错误处理和日志
- 使用 FastAPI 等框架提供 API

## 相关资源

- [LangChain 文档](https://python.langchain.com/)
- [Chroma 文档](https://docs.trychroma.com/)
- [完整教程](../../tutorials/01-basic-rag.md)

## 许可证

MIT License

"""
基础 RAG 系统示例

这个示例展示了如何使用 LangChain 构建一个简单的文档问答系统。

依赖:
- langchain
- langchain-community
- langchain-openai
- chromadb
- tiktoken

使用:
1. 设置环境变量: export OPENAI_API_KEY="your-key"
2. 运行: python basic_rag.py
"""

from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import RetrievalQA
from langchain_core.documents import Document
import os


def create_sample_documents():
    """创建示例文档"""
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
        """,
        """
        Self-RAG 是一种改进的 RAG 方法，它通过自我反思机制来提高生成质量。
        Self-RAG 可以自主决定何时检索、检索什么内容，并对生成的内容进行
        批判性评估，从而产生更准确、更可靠的答案。
        """
    ]

    return [Document(page_content=text.strip()) for text in documents_text]


def setup_rag_system(documents):
    """
    设置 RAG 系统

    Args:
        documents: 文档列表

    Returns:
        qa_chain: 问答链
    """
    # 1. 文本分块
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        length_function=len,
    )
    texts = text_splitter.split_documents(documents)
    print(f"✓ 分块后的文档数量: {len(texts)}")

    # 2. 创建嵌入模型
    embeddings = OpenAIEmbeddings()

    # 3. 创建向量数据库
    vectorstore = Chroma.from_documents(
        documents=texts,
        embedding=embeddings,
        persist_directory="./chroma_db"
    )
    print("✓ 向量数据库创建完成！")

    # 4. 创建检索器
    retriever = vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 3}
    )

    # 5. 创建 LLM
    llm = ChatOpenAI(
        model_name="gpt-3.5-turbo",
        temperature=0
    )

    # 6. 创建 RAG 链
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=True,
    )

    return qa_chain


def ask_question(qa_chain, question):
    """
    提问并显示结果

    Args:
        qa_chain: 问答链
        question: 问题
    """
    print(f"\n{'='*80}")
    print(f"问题: {question}")
    print('='*80)

    result = qa_chain.invoke({"query": question})

    print(f"\n答案:\n{result['result']}")

    print(f"\n来源文档 (共 {len(result['source_documents'])} 个):")
    for i, doc in enumerate(result['source_documents'], 1):
        print(f"\n--- 文档 {i} ---")
        content = doc.page_content.strip()
        # 限制显示长度
        max_len = 150
        if len(content) > max_len:
            content = content[:max_len] + "..."
        print(content)


def main():
    """主函数"""
    # 检查 API key
    if not os.getenv("OPENAI_API_KEY"):
        print("错误: 请设置 OPENAI_API_KEY 环境变量")
        print("使用: export OPENAI_API_KEY='your-key'")
        return

    print("初始化 RAG 系统...")
    print("-" * 80)

    # 创建文档
    documents = create_sample_documents()
    print(f"✓ 创建了 {len(documents)} 个示例文档")

    # 设置 RAG 系统
    qa_chain = setup_rag_system(documents)

    # 测试问题
    questions = [
        "什么是 MRAG？",
        "RAG 有哪些优势？",
        "有哪些常见的 RAG 框架？",
        "Self-RAG 是什么？",
    ]

    print("\n\n开始问答测试...")
    print("=" * 80)

    for question in questions:
        ask_question(qa_chain, question)

    print("\n\n" + "=" * 80)
    print("测试完成！")
    print("=" * 80)

    # 交互式问答
    print("\n\n进入交互模式（输入 'quit' 退出）:")
    while True:
        question = input("\n你的问题: ").strip()
        if question.lower() in ['quit', 'exit', 'q']:
            print("再见！")
            break
        if question:
            ask_question(qa_chain, question)


if __name__ == "__main__":
    main()

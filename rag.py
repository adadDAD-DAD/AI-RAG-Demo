from embedding import build_vector_store, search_similar_chunks

def split_text(text, chunk_size=300, overlap=50):
    """
    按段落切分文本。
    如果遇到“第X条”这类标题，会把标题和后面的正文合并成一个 chunk。
    更适合员工手册、规章制度、企业文档。
    """
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    chunks = []
    current_chunk = ""

    for line in lines:
        # 判断是否是标题行，例如：第一条：工作时间
        is_title = (
            line.startswith("第一条")
            or line.startswith("第二条")
            or line.startswith("第三条")
            or line.startswith("第四条")
            or line.startswith("第五条")
            or line.startswith("第六条")
            or line.startswith("第七条")
            or line.startswith("第八条")
            or line.startswith("第九条")
            or line.startswith("第十条")
        )

        if is_title:
            if current_chunk.strip():
                chunks.append(current_chunk.strip())
            current_chunk = line
        else:
            if current_chunk:
                current_chunk += "\n" + line
            else:
                current_chunk = line

    if current_chunk.strip():
        chunks.append(current_chunk.strip())

    return chunks

def build_rag_index(text):
    """
    从原始文本构建 RAG 检索索引

    参数:
        text: 文档原文

    返回:
        chunks: 文本块
        index: FAISS索引
        embeddings: 文本向量
    """
    chunks = split_text(text)
    index, embeddings = build_vector_store(chunks)

    return chunks, index, embeddings


def retrieve_context(question, chunks, index, top_k=3):
    """
    根据用户问题检索相关上下文
    """
    related_chunks = search_similar_chunks(
        query=question,
        chunks=chunks,
        index=index,
        top_k=top_k
    )

    context = "\n\n".join(related_chunks)

    return context


def build_prompt(question, context):
    """
    构造发送给大模型的 Prompt
    """
    prompt = f"""
你是一个企业知识库问答助手。
请严格根据下面提供的资料回答用户问题。
如果资料中没有答案，请回答：根据已有资料无法确定。

【资料】
{context}

【用户问题】
{question}

【回答】
"""
    return prompt

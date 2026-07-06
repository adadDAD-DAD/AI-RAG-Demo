from sentence_transformers import SentenceTransformer
import faiss
import numpy as np


MODEL_PATH = "./models/bge-small-zh-v1.5"


def load_embedding_model():
    """
    加载本地中文 Embedding 模型
    """
    model = SentenceTransformer(MODEL_PATH)
    return model


def build_vector_store(chunks):
    """
    根据文本块构建 FAISS 向量库

    参数:
        chunks: List[str]，切分后的文本片段

    返回:
        index: FAISS 向量索引
        embeddings: 文本向量
    """
    model = load_embedding_model()

    embeddings = model.encode(
        chunks,
        normalize_embeddings=True
    )

    embeddings = np.array(embeddings).astype("float32")

    dim = embeddings.shape[1]
    index = faiss.IndexFlatIP(dim)
    index.add(embeddings)

    return index, embeddings


def search_similar_chunks(query, chunks, index, top_k=3):
    """
    根据用户问题，从文本块中检索最相关的内容

    参数:
        query: 用户问题
        chunks: 原始文本块列表
        index: FAISS索引
        top_k: 返回前几个结果

    返回:
        检索到的文本块列表
    """
    model = load_embedding_model()

    query_embedding = model.encode(
        [query],
        normalize_embeddings=True
    )

    query_embedding = np.array(query_embedding).astype("float32")

    scores, indices = index.search(query_embedding, top_k)

    results = []
    for idx in indices[0]:
        if idx != -1:
            results.append(chunks[idx])

    return results

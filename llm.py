def generate_answer(question, context):
    """
    免费版答案生成：
    不调用付费大模型，根据检索到的资料组织一个更自然的回答。
    """

    if not context.strip():
        return "根据已有资料无法确定。"

    answer = f"""关于“{question}”，根据知识库资料：

{context}

因此，建议按照上述制度要求办理。"""

    return answer

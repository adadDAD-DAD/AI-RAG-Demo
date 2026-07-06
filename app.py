import streamlit as st
from rag import build_rag_index, retrieve_context, build_prompt
from llm import generate_answer
from utils import read_uploaded_file


st.set_page_config(
    page_title="企业知识库 RAG 免费版",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 企业知识库 RAG 免费版")
st.write("当前版本：BGE 中文 Embedding + FAISS 检索 + TXT/PDF 文档问答 + 免费答案生成")

default_text = """员工报销需要先提交发票和审批单。
差旅费用需要经过部门负责人审批。
年假申请需要提前三天在人事系统提交。
公司电脑损坏需要联系信息技术部门。
如果员工需要申请加班餐补，需要在当日提交申请。
"""

st.sidebar.header("知识库设置")

uploaded_file = st.sidebar.file_uploader(
    "上传知识库文件",
    type=["txt", "pdf"]
)

if uploaded_file is not None:
    knowledge_text = read_uploaded_file(uploaded_file)
    st.sidebar.success(f"已上传文件：{uploaded_file.name}")
else:
    knowledge_text = default_text

knowledge_text = st.text_area(
    "知识库文本内容",
    value=knowledge_text,
    height=260
)

question = st.text_input(
    "请输入你的问题",
    value="出差费用怎么报销？"
)

top_k = st.slider(
    "召回资料数量 Top-K",
    min_value=1,
    max_value=5,
    value=1
)

if st.button("开始问答"):
    if not knowledge_text.strip():
        st.warning("请先输入或上传知识库文本")
    elif not question.strip():
        st.warning("请输入问题")
    else:
        with st.spinner("正在构建向量库、检索资料并生成回答..."):
            chunks, index, embeddings = build_rag_index(knowledge_text)

            context = retrieve_context(
                question=question,
                chunks=chunks,
                index=index,
                top_k=top_k
            )

            prompt = build_prompt(question, context)

            answer = generate_answer(question, context)

        st.subheader("最终回答")
        st.success(answer)

        st.subheader("检索到的资料")
        st.write(context)

        with st.expander("查看最终 Prompt"):
            st.code(prompt, language="text")

        with st.expander("查看切分后的文本块"):
            for i, chunk in enumerate(chunks):
                st.markdown(f"**Chunk {i + 1}**")
                st.write(chunk)

        st.info("免费版 RAG 流程运行成功：已完成文档解析、语义检索和答案生成")

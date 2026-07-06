# 企业知识库 RAG 免费版

## 项目简介

本项目是一个基于 RAG（Retrieval-Augmented Generation，检索增强生成）的企业知识库问答系统。

系统支持上传 TXT/PDF 文档，自动解析文档内容，使用 BGE 中文 Embedding 模型进行语义向量化，并通过 FAISS 向量数据库完成 Top-K 语义检索，最后根据检索到的资料生成回答。

当前版本为免费版，不依赖付费大模型 API，适合作为 RAG 原理学习、AI 产品 Demo、实习简历项目展示。

## 功能特点

- 支持 TXT/PDF 文档上传
- 支持中文企业制度、员工手册、知识库文档问答
- 使用 BGE 中文 Embedding 模型进行语义向量化
- 使用 FAISS 构建本地向量检索库
- 支持 Top-K 相关资料召回
- 支持查看检索到的资料
- 支持查看最终 Prompt
- 支持查看切分后的文本块
- 免费运行，不依赖付费 API
- 预留大模型 API 扩展接口

## 技术栈

- Python
- Streamlit
- SentenceTransformers
- BGE 中文 Embedding
- FAISS
- pypdf
- NumPy

## 项目结构

```text
AI-RAG-Demo
├── app_rag_test.py       # Streamlit 页面
├── rag.py                # RAG 流程：切分、检索、Prompt 构造
├── embedding.py          # Embedding 模型加载与 FAISS 检索
├── llm.py                # 免费版答案生成模块
├── utils.py              # TXT/PDF 文件解析
├── requirements.txt      # 项目依赖
├── README.md             # 项目说明
└── models/               # 本地 Embedding 模型，不上传 GitHub

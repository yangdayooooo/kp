"""
企业知识库 - Chroma 向量存储模块
"""
from pathlib import Path
from typing import List, Optional
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
import config


class VectorStore:
    """Chroma 向量存储管理器"""
    
    def __init__(self, persist_directory: Path = config.CHROMA_DIR):
        self.persist_directory = persist_directory
        
        # 使用 DeepSeek 的 embedding（通过 OpenAI 兼容接口）
        self.embeddings = OpenAIEmbeddings(
            api_key=config.DEEPSEEK_API_KEY,
            base_url=config.DEEPSEEK_BASE_URL,
            model="text-embedding-3-small"  # 或其他支持的 embedding 模型
        )
        
        # 初始化或加载向量数据库
        self.db = None
        self._load_db()
    
    def _load_db(self):
        """加载或创建向量数据库"""
        try:
            self.db = Chroma(
                persist_directory=str(self.persist_directory),
                embedding_function=self.embeddings
            )
            print(f"✅ 已加载向量数据库: {self.persist_directory}")
        except Exception as e:
            print(f"⚠️ 创建新的向量数据库: {e}")
            self.db = Chroma(
                persist_directory=str(self.persist_directory),
                embedding_function=self.embeddings
            )
    
    def add_documents(self, documents: List[Document]):
        """添加文档到向量数据库"""
        if not documents:
            return
        
        # 添加文档
        self.db.add_documents(documents)
        
        # 持久化
        self.db.persist()
        
        print(f"✅ 已添加 {len(documents)} 个文档片段到向量数据库")
    
    def search(self, query: str, top_k: int = None) -> List[Document]:
        """搜索相关文档"""
        if top_k is None:
            top_k = config.TOP_K
        
        results = self.db.similarity_search(query, k=top_k)
        return results
    
    def get_retriever(self, search_kwargs: dict = None):
        """获取检索器（用于 LangChain 链）"""
        if search_kwargs is None:
            search_kwargs = {"k": config.TOP_K}
        
        return self.db.as_retriever(search_kwargs=search_kwargs)
    
    def delete_collection(self):
        """删除整个集合（清空知识库）"""
        self.db.delete_collection()
        self._load_db()
        print("✅ 已清空知识库")
    
    def get_collection_stats(self) -> dict:
        """获取集合统计信息"""
        try:
            count = self.db._collection.count()
            return {"document_count": count}
        except:
            return {"document_count": 0}

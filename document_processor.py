"""
企业知识库 - 文档处理模块
支持 PDF 和 Word 文档
"""
from pathlib import Path
from typing import List
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import docx


class DocumentProcessor:
    """文档处理器"""
    
    def __init__(self, chunk_size: int = 800, chunk_overlap: int = 120):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=["\n\n", "\n", "。", "；", " ", ""]
        )
    
    def load_pdf(self, file_path: Path) -> List[Document]:
        """加载 PDF 文档"""
        loader = PyPDFLoader(str(file_path))
        documents = loader.load()
        
        # 添加源文件信息
        for doc in documents:
            doc.metadata["source"] = file_path.name
            doc.metadata["type"] = "pdf"
        
        return documents
    
    def load_word(self, file_path: Path) -> List[Document]:
        """加载 Word 文档"""
        doc = docx.Document(str(file_path))
        
        # 提取文本
        full_text = []
        for para in doc.paragraphs:
            if para.text.strip():
                full_text.append(para.text)
        
        # 合并为单个文档
        content = "\n".join(full_text)
        
        document = Document(
            page_content=content,
            metadata={
                "source": file_path.name,
                "type": "word"
            }
        )
        
        return [document]
    
    def load_document(self, file_path: Path) -> List[Document]:
        """根据文件类型加载文档"""
        suffix = file_path.suffix.lower()
        
        if suffix == ".pdf":
            return self.load_pdf(file_path)
        elif suffix in [".docx", ".doc"]:
            return self.load_word(file_path)
        else:
            raise ValueError(f"不支持的文件格式: {suffix}")
    
    def split_documents(self, documents: List[Document]) -> List[Document]:
        """分割文档为小块"""
        return self.text_splitter.split_documents(documents)
    
    def process_file(self, file_path: Path) -> List[Document]:
        """处理单个文件：加载并分割"""
        # 加载文档
        documents = self.load_document(file_path)
        
        # 分割文档
        chunks = self.split_documents(documents)
        
        return chunks
    
    def process_directory(self, directory: Path) -> List[Document]:
        """处理目录中的所有文档"""
        all_chunks = []
        
        # 支持的文件扩展名
        supported_extensions = {".pdf", ".docx", ".doc"}
        
        # 遍历目录
        for file_path in directory.iterdir():
            if file_path.is_file() and file_path.suffix.lower() in supported_extensions:
                try:
                    chunks = self.process_file(file_path)
                    all_chunks.extend(chunks)
                    print(f"✅ 已处理: {file_path.name} ({len(chunks)} 个片段)")
                except Exception as e:
                    print(f"❌ 处理失败: {file_path.name} - {e}")
        
        return all_chunks

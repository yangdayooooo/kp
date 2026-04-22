# 🏢 企业知识库助手

基于 LangChain + DeepSeek + Chroma 的企业级知识问答系统。

## ✨ 功能特性

- 📄 **多文档支持**：PDF、Word（.docx）文档自动解析
- 🔍 **智能检索**：基于 Chroma 向量数据库的语义搜索
- 💬 **对话历史**：自动保存和管理多轮对话记录
- 🎯 **精准回答**：基于文档内容，不编造信息
- 🖥️ **友好界面**：Streamlit 实现的简洁 Web UI

## 📁 项目结构

```
enterprise_kb/
├── app.py                 # Streamlit 主应用
├── config.py              # 配置文件
├── document_processor.py  # 文档处理模块
├── vector_store.py        # Chroma 向量存储
├── chat_history.py        # 对话历史管理
├── requirements.txt       # 依赖清单
├── .env                   # 环境变量（需创建）
├── .env.example           # 环境变量模板
├── data/                  # 数据目录
│   ├── documents/         # 上传的文档
│   └── history/           # 对话历史
└── chroma_db/             # 向量数据库持久化
```

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

复制 `.env.example` 为 `.env`，并填入你的 DeepSeek API Key：

```bash
cp .env.example .env
```

编辑 `.env`：
```env
DEEPSEEK_API_KEY=your_api_key_here
```

### 3. 运行应用

```bash
streamlit run app.py
```

浏览器会自动打开 `http://localhost:8501`

## 📖 使用指南

### 上传文档
1. 在左侧边栏点击"浏览文件"
2. 选择 PDF 或 Word 文档（可多选）
3. 点击"🚀 处理文档"按钮
4. 等待处理完成

### 开始对话
1. 在底部输入框输入问题
2. AI 会基于上传的文档回答
3. 对话历史自动保存

### 管理会话
- **新建会话**：点击"➕ 新建会话"
- **切换会话**：在侧边栏选择已有会话
- **清空历史**：点击"🗑️ 清空当前会话"

### 知识库管理
- 在侧边栏查看文档片段数量
- 点击"⚠️ 清空知识库"删除所有文档

## ⚙️ 高级配置

在 `.env` 文件中可调整：

```env
# 文本分割参数
CHUNK_SIZE=800        # 每个片段的字符数
CHUNK_OVERLAP=120     # 片段重叠字符数

# 检索参数
TOP_K=5               # 每次检索返回的片段数
```

## 📝 注意事项

1. **API Key 安全**：`.env` 文件已加入 `.gitignore`，不会提交到 Git
2. **文档格式**：目前支持 PDF 和 Word (.docx) 格式
3. **数据持久化**：
   - 向量数据库保存在 `chroma_db/` 目录
   - 对话历史保存在 `data/history/` 目录
   - 上传的文档保存在 `data/documents/` 目录

## 🔧 故障排除

### 问题：无法连接到 DeepSeek API
**解决**：检查 `.env` 中的 `DEEPSEEK_API_KEY` 是否正确

### 问题：文档处理失败
**解决**：
- 确保文档不是扫描版 PDF（需要 OCR）
- Word 文档需为 .docx 格式

### 问题：回答不准确
**解决**：
- 调整 `CHUNK_SIZE` 和 `CHUNK_OVERLAP`
- 确保上传的文档包含相关信息

## 📄 许可证

MIT License

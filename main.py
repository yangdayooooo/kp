import streamlit as st
import requests
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 页面配置
st.title("KP助手")
st.write(" 欢迎使用kp助手")

# 从环境变量读取 Dify 配置
DIFY_API_KEY = os.getenv("DIFY_API_KEY")
DIFY_API_URL = os.getenv("DIFY_API_URL", "https://api.dify.ai/v1")

# 检查配置
if not DIFY_API_KEY:
    st.error("⚠️ 请先配置 DIFY_API_KEY 环境变量")
    st.stop()

# 初始化会话状态
if "messages" not in st.session_state:
    st.session_state.messages = []
if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = None

# 显示聊天历史
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 用户输入
if prompt := st.chat_input("请输入你的问题..."):
    # 显示用户消息
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # 调用 Dify API
    with st.chat_message("assistant"):
        with st.spinner("AI 思考中..."):
            try:
                headers = {
                    "Authorization": f"Bearer {DIFY_API_KEY}",
                    "Content-Type": "application/json"
                }
                
                payload = {
                    "inputs": {},
                    "query": prompt,
                    "response_mode": "blocking",  # "blocking" 或 "streaming"
                    "conversation_id": st.session_state.conversation_id,
                    "user": "user-001"  # 用户标识，可以自定义
                }
                
                # 增加超时时间到 120 秒
                response = requests.post(
                    f"{DIFY_API_URL}/chat-messages",
                    headers=headers,
                    json=payload,
                    timeout=120
                )
                
                if response.status_code == 200:
                    result = response.json()
                    answer = result.get("answer", "无回答")
                    
                    # 保存会话 ID（用于多轮对话）
                    st.session_state.conversation_id = result.get("conversation_id")
                    
                    st.markdown(answer)
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                else:
                    error_msg = f"请求失败：{response.status_code} - {response.text}"
                    st.error(error_msg)
                    
            except Exception as e:
                st.error(f"请求出错：{str(e)}")
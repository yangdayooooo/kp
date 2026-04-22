"""
直接测试 Dify API 调用
"""
import requests
import os
from dotenv import load_dotenv
from pathlib import Path

# 加载环境变量
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(dotenv_path=BASE_DIR / ".env")

DIFY_API_KEY = os.getenv("DIFY_API_KEY")
DIFY_API_URL = os.getenv("DIFY_API_URL")

print("=" * 60)
print("Dify API 直接测试")
print("=" * 60)
print(f"API URL: {DIFY_API_URL}")
print(f"API Key: {DIFY_API_KEY[:10]}...")
print()

# 准备请求
headers = {
    "Authorization": f"Bearer {DIFY_API_KEY}",
    "Content-Type": "application/json"
}

payload = {
    "inputs": {},
    "query": "你好",
    "response_mode": "blocking",
    "conversation_id": None,
    "user": "test-user"
}

print("发送请求...")
print(f"URL: {DIFY_API_URL}/chat-messages")
print()

try:
    response = requests.post(
        f"{DIFY_API_URL}/chat-messages",
        headers=headers,
        json=payload,
        timeout=120  # 增加到 120 秒
    )
    
    print(f"状态码: {response.status_code}")
    print()
    
    if response.status_code == 200:
        result = response.json()
        print("✅ 成功!")
        print(f"回答: {result.get('answer')}")
    else:
        print(f"❌ 失败: {response.status_code}")
        print(f"响应: {response.text}")
        
except requests.exceptions.Timeout:
    print("❌ 请求超时 (120秒)")
    print("可能原因：")
    print("1. Dify 应用没有配置 LLM 模型")
    print("2. 服务器响应太慢")
    print("3. 网络不稳定")
except Exception as e:
    print(f"❌ 错误: {e}")

print("=" * 60)

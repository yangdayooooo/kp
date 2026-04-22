"""
测试 Dify API 连接
"""
import requests
import os
from dotenv import load_dotenv
from pathlib import Path

# 获取当前文件所在目录
BASE_DIR = Path(__file__).resolve().parent
ENV_PATH = BASE_DIR / ".env"

print("=" * 50)
print("Dify API Connection Test")
print("=" * 50)
print(f"Looking for .env at: {ENV_PATH}")
print(f".env exists: {ENV_PATH.exists()}")
print()

# 加载环境变量（显式指定路径）
if ENV_PATH.exists():
    load_dotenv(dotenv_path=ENV_PATH, override=True)
    print("[OK] .env file loaded")
else:
    print("[WARNING] .env file not found, trying default...")
    load_dotenv()

# 读取配置
DIFY_API_KEY = os.getenv("DIFY_API_KEY")
DIFY_API_URL = os.getenv("DIFY_API_URL")

print(f"DIFY_API_KEY from env: {DIFY_API_KEY[:15] if DIFY_API_KEY else 'Not found'}...")
print(f"DIFY_API_URL from env: {DIFY_API_URL if DIFY_API_URL else 'Not found'}")
print()

# 使用默认值
if not DIFY_API_URL:
    DIFY_API_URL = "https://api.dify.ai/v1"
    print(f"[INFO] Using default API URL: {DIFY_API_URL}")

# 检查配置
if not DIFY_API_KEY:
    print("[ERROR] DIFY_API_KEY is not configured")
    print("Please check your .env file")
    exit(1)

print(f"[OK] API Key: {DIFY_API_KEY[:10]}...")
print(f"[OK] API URL: {DIFY_API_URL}")
print()

# 测试连接
headers = {
    "Authorization": f"Bearer {DIFY_API_KEY}",
    "Content-Type": "application/json"
}

# 发送测试消息
test_payload = {
    "inputs": {},
    "query": "Hello, this is a test message",
    "response_mode": "blocking",
    "conversation_id": None,
    "user": "test-user"
}

print("Sending test request...")
print("-" * 50)

try:
    response = requests.post(
        f"{DIFY_API_URL}/chat-messages",
        headers=headers,
        json=test_payload,
        timeout=30
    )
    
    print(f"Status Code: {response.status_code}")
    print()
    
    if response.status_code == 200:
        result = response.json()
        print("[SUCCESS] Connection successful!")
        print(f"AI Response: {result.get('answer', 'No answer')}")
        print(f"Conversation ID: {result.get('conversation_id', 'None')}")
    elif response.status_code == 401:
        print("[FAILED] Authentication failed: Invalid API Key")
        print(f"Error details: {response.text}")
    elif response.status_code == 404:
        print("[FAILED] API endpoint not found")
        print(f"Please check your API URL: {DIFY_API_URL}/chat-messages")
    else:
        print(f"[FAILED] Request failed: {response.status_code}")
        print(f"Error details: {response.text}")
        
except requests.exceptions.ConnectionError:
    print("[FAILED] Connection error: Cannot connect to server")
    print(f"Please check your network or API URL: {DIFY_API_URL}")
except requests.exceptions.Timeout:
    print("[FAILED] Request timeout: Server response too slow")
except Exception as e:
    print(f"[FAILED] Error: {str(e)}")

print("-" * 50)

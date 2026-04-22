"""
检查网络连接和 API 地址
"""
import requests
import socket

def check_host(host, port=443):
    """检查主机是否可连接"""
    try:
        sock = socket.create_connection((host, port), timeout=5)
        sock.close()
        return True
    except Exception as e:
        return False, str(e)

# 测试几个可能的 Dify 地址
test_urls = [
    ("api.dify.ai", "Dify 官方 API"),
    ("dify.anspire.cn", "可能的私有部署地址"),
    ("api.dify.anspire.cn", "当前配置的地址"),
]

print("=" * 60)
print("网络连接检查")
print("=" * 60)

for host, desc in test_urls:
    result = check_host(host)
    if result is True:
        print(f"[OK] {desc} ({host}): 可连接")
    else:
        print(f"[FAIL] {desc} ({host}): 无法连接 - {result[1]}")

print()
print("=" * 60)
print("建议检查")
print("=" * 60)
print("""
1. 请登录你的 Dify 平台
2. 进入应用 -> 访问 API
3. 查看 "API 端点" 的完整地址
4. 将该地址填入 .env 文件的 DIFY_API_URL

常见格式：
- https://api.dify.ai/v1  (官方云)
- https://your-domain.com/v1  (私有部署)
""")

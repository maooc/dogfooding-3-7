import urllib.request
import urllib.error
import json

BASE_URL = "http://127.0.0.1:8000"

def post(url, data):
    req = urllib.request.Request(
        url,
        data=json.dumps(data).encode(),
        headers={"Content-Type": "application/json"},
        method="POST"
    )
    with urllib.request.urlopen(req) as resp:
        return resp.status, json.loads(resp.read().decode())

def get(url, headers=None):
    req = urllib.request.Request(url, headers=headers or {}, method="GET")
    with urllib.request.urlopen(req) as resp:
        return resp.status, json.loads(resp.read().decode())

def put(url, data, headers=None):
    req = urllib.request.Request(
        url,
        data=json.dumps(data).encode(),
        headers=dict({"Content-Type": "application/json"}, **(headers or {})),
        method="PUT"
    )
    with urllib.request.urlopen(req) as resp:
        return resp.status, json.loads(resp.read().decode()) if resp.length else None

def delete(url, headers=None):
    req = urllib.request.Request(url, headers=headers or {}, method="DELETE")
    with urllib.request.urlopen(req) as resp:
        return resp.status, None

print("=" * 60)
print("测试 1: 用户注册")
print("=" * 60)
register_data = {
    "email": "tester@example.com",
    "password": "TestPass123",
    "full_name": "测试用户"
}
status, result = post(f"{BASE_URL}/users/register", register_data)
print(f"状态码: {status}")
print(f"响应: {result}")
assert status == 201, "注册失败！"
print("✅ 注册成功\n")

print("=" * 60)
print("测试 2: 用户登录获取 Token")
print("=" * 60)
login_data = {
    "email": "tester@example.com",
    "password": "TestPass123"
}
status, result = post(f"{BASE_URL}/users/login", login_data)
print(f"状态码: {status}")
print(f"响应: {result}")
assert status == 200, "登录失败！"
token = result["access_token"]
print(f"✅ 登录成功，Token: {token[:50]}...\n")

print("=" * 60)
print("测试 3: GET /users/me - 获取当前用户信息")
print("=" * 60)
headers = {"Authorization": f"Bearer {token}"}
status, result = get(f"{BASE_URL}/users/me", headers=headers)
print(f"状态码: {status}")
print(f"响应: {result}")
assert status == 200, "获取用户信息失败！"
assert result["email"] == "tester@example.com", "用户邮箱不匹配！"
print("✅ 获取用户信息成功\n")

print("=" * 60)
print("测试 4: PUT /users/me - 更新当前用户信息")
print("=" * 60)
update_data = {
    "full_name": "更新后的姓名"
}
status, result = put(f"{BASE_URL}/users/me", update_data, headers=headers)
print(f"状态码: {status}")
print(f"响应: {result}")
assert status == 200, "更新用户信息失败！"
assert result["full_name"] == "更新后的姓名", "用户姓名未更新！"
print("✅ 更新用户信息成功\n")

print("=" * 60)
print("测试 5: 验证更新后的 GET /users/me")
print("=" * 60)
status, result = get(f"{BASE_URL}/users/me", headers=headers)
print(f"状态码: {status}")
print(f"响应: {result}")
assert result["full_name"] == "更新后的姓名", "更新后验证失败！"
print("✅ 更新后验证成功\n")

print("=" * 60)
print("测试 6: DELETE /users/me - 删除当前用户账号")
print("=" * 60)
status, _ = delete(f"{BASE_URL}/users/me", headers=headers)
print(f"状态码: {status}")
assert status == 204, "删除用户失败！"
print("✅ 删除用户账号成功\n")

print("=" * 60)
print("测试 7: 删除后验证无法访问")
print("=" * 60)
try:
    status, result = get(f"{BASE_URL}/users/me", headers=headers)
    print(f"状态码: {status} - 应该失败但没有！")
    assert False, "删除后仍能访问，不正常！"
except urllib.error.HTTPError as e:
    print(f"状态码: {e.code} (预期: 401)")
    print(f"✅ 删除后无法访问，验证通过\n")

print("🎉🎉🎉 所有接口测试全部通过！Token 认证链路完全畅通！ 🎉🎉🎉")

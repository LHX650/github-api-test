import requests
response = requests.get("https://api.github.com")

print("状态码:", response.status_code)
print("返回内容:", response.text[:200])
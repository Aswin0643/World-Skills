import requests
r1 = requests.get("https://jsonplaceholder.typicode.com/posts/1")
assert r1.status_code == 200, "Expected 200"
b1 = r1.json()
print(f"[1] status={r1.status_code} userId={b1['userId']}")

payload = {
    "title": "Test post",
    "body": "Content here",
    "userId": 1
}

r2 = requests.post("https://jsonplaceholder.typicode.com/posts", json=payload)
assert r2.status_code == 201, "Expected 201"
b2 = r2.json()
print(f"[2] status={r2.status_code} id={b2['id']}")

r3 = requests.get("https://jsonplaceholder.typicode.com/posts/9999")
assert r3.status_code == 404, "Expected 404"
b3 = r3.json()
print(f"[3] status={r3.status_code} body={b3}")
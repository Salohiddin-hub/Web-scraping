import requests

url="https://httpbin.org/get"

link=requests.get("https://httpbin.org/get", timeout=10)
link_text=link.text

print(link)
print(link_text)
print(link.status_code)
print(type(link.json()))
print(link.json()["url"])

url_2="https://httpbin.org/post"
student = {
    "name": "Salohiddin",
    "language": "Python",
    "level": "Beginner"
}
link_2=requests.post(url_2, data=student, timeout=10)

print(link_2.status_code)
print(link_2.json()["url"])
print(link_2.json()["form"])
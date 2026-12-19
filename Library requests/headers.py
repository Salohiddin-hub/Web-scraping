import requests

url="https://httpbin.org/headers"

header={"User-agent" : "Salohiddin-Scraper/1.0",
        "Accept" : "application/json"}

response=requests.get(url, headers=header, timeout=10)
response_text=response.text
data=response.json()

print(response.status_code)
print(data["headers"])
print(data["headers"]["User-Agent"])

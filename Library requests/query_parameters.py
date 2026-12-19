import requests

url="https://httpbin.org/get"
parameters={"search": "laptop",
            "min_price":"500",
            "max_price":"1500",
            "page":"2"}
response=requests.get(url,params=parameters, timeout=10)

data=response.json()

print(response.status_code)
print(data["url"])
print(data["args"])
print(data["args"]["search"])
print(data["args"]["page"])

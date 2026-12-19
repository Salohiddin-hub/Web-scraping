import requests

urls=["https://httpbin.org/status/200",
      "https://httpbin.org/status/404",
      "https://httpbin.org/status/500"]

for url in urls:
    try:
        response=requests.get(url, timeout=10)
        response.raise_for_status()
        
        print(f"{url} ->Success")
    except requests.exceptions.Timeout:
        print(f"{url} -> Timeout!")
    except requests.exceptions.HTTPError as e:
        print(f"{url} -> HTTP Error {e.response.raise_for_status}")
    except requests.exceptions.RequestException as e:
        print(f"{url} -> Request Error: {e}")

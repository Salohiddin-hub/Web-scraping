# Import the requests library.
# Send a GET request to [https://example.com](https://example.com).
# Print the HTTP status code.
# Print the first 100 characters of the response text.
# Print the data type of response.text.

import requests
response=requests.get("https://example.com", timeout=10)
text_link=response.text

print(text_link)
print(response.status_code)
print(text_link[:100])
print(type(text_link))
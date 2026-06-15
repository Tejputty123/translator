import requests

text = "Hello, how are you?"

url = "https://api.mymemory.translated.net/get"

params = {
    "q": text,
    "langpair": "en|te"
}

response = requests.get(url, params=params)

data = response.json()

print(data["responseData"]["translatedText"])
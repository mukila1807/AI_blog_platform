import requests

# URL of your backend POST API
url = "http://127.0.0.1:5000/posts/"

# Data you want to send
data = {
    "title": "Test Post from Python",
    "content": "This is a test post"
}

# Send POST request
response = requests.post(url, json=data)

# Print response from server
print("Status Code:", response.status_code)
print("Response:", response.json())

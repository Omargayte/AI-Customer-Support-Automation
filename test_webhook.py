import requests

url = "http://127.0.0.1:8000/webhook/support"
sample_ticket = {
    "customer_name": "John Doe",
    "email": "john.doe@example.com",
    "message": "Hi, I upgraded to the Pro Plan two hours ago, but my account features are still locked and I have an urgent client meeting soon!"
}

response = requests.post(url, json=sample_ticket)
print("Status Code:", response.status_code)
print("AI Response:\n", response.json())

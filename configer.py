from configer  import HF_API_KEY
import requests
def classify_text(text):
    API_URL = "https://api-inference.huggingface.co/models/distilbert-base-uncased-fintuned-sst-2-english"
    headers = {"Authorization": f"Bearer {HF_API_KEY}"}
    payload = {"inputs": text}
    response = requests.post(API_URL, headers=headers, json=payload)
    return response.json()
if __name__ == "__main__":
    sample_text = "I love using the face hugger api!"
    result = classify_text(sample_text)
    print(result)
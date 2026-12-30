import os
from urllib.parse import quote

import requests
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), '.env'))

backend_url = os.getenv(
    'backend_url', default="http://localhost:3030").rstrip('/')
sentiment_analyzer_url = os.getenv(
    'sentiment_analyzer_url',
    default="http://localhost:5050/").rstrip('/') + '/'


def get_request(endpoint):
    try:
        response = requests.get(backend_url + endpoint, timeout=10)
        response.raise_for_status()
        return response.json()
    except (requests.RequestException, ValueError) as error:
        print("GET request failed:", error)
        return None


def analyze_review_sentiments(text):
    url = sentiment_analyzer_url + "analyze/" + quote(text, safe='')
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except (requests.RequestException, ValueError) as error:
        print("Sentiment request failed:", error)
        return None


def post_review(data_dict):
    try:
        response = requests.post(
            backend_url + "/insert_review", json=data_dict, timeout=10)
        response.raise_for_status()
        return response.json()
    except (requests.RequestException, ValueError) as error:
        print("POST request failed:", error)
        return None

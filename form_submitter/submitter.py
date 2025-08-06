import requests
from bs4 import BeautifulSoup
from form_submitter.config import FORM_URL, HEADERS

def submit_form(data):
    try:
        response = requests.post(FORM_URL, data=data, headers=HEADERS, timeout=10)
        response.raise_for_status()
        print(f"Form submitted for user: {data.get('username')}")
        print(f"Response Status: {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"Error submitting form for user: {data.get('username')} | {e}")

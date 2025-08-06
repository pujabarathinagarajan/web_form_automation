import requests
from bs4 import BeautifulSoup
from form_submitter.config import FORM_URL, HEADERS

def submit_form(data):
    try:
        response = requests.post(FORM_URL, data=data, headers=HEADERS, timeout=10)
        response.raise_for_status()

        print(f"\nSubmitting request for: {data.get('username')}")
        print(f"Form submitted for user: {data.get('username')}")
        print(f"Response Status: {response.status_code}")

        # Parse the HTML response
        soup = BeautifulSoup(response.content, 'html.parser')
        submitted_divs = soup.select('.form-results > div[data-hasvalue="yes"]')

        if submitted_divs:
            print("Submitted Values:")
            
            for div in submitted_divs:
                key_tag = div.find('p')
                value_tags = div.find_all('li')
                if key_tag and value_tags:
                    key = key_tag.get_text(strip=True)
                    values = [li.get_text(strip=True) for li in value_tags]
                    if len(values) == 1:
                        print(f"{key}: {values[0]}")
                    else:
                        print(f"{key}: {values}")
            print("-" * 50)
        else:
            print("⚠️ Could not find submitted values in the response.")

    except requests.exceptions.RequestException as e:
        print(f"Error submitting form for user: {data.get('username')} | {e}")

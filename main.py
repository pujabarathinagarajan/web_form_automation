import json
from form_submitter.submitter import submit_form

def main():
    try:
        with open('data/requests.json', 'r') as file:
            form_requests = json.load(file)
    except Exception as e:
        print(f"Failed to read requests.json: {e}")
        return

    for idx, request_data in enumerate(form_requests, 1):
        print(f"\nSubmitting request {idx} for: {request_data.get('username')}")
        submit_form(request_data)

if __name__ == "__main__":
    main()

import requests

def get_data(url):
    r = requests.get(url)
    try:
        if r.status_code == 200:
            data = r.json()
    except Exception as e:
        print(f"There was as an error {e}")
    return data if data else []
 
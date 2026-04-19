import requests
import time

def ping_service(url):
    try:
        start_time = time.time()
        response = requests.get(url, timeout=5)
        latency = round(time.time() - start_time, 4)
        return response.status_code, latency, None
    except requests.exceptions.RequestException as e:
        return None, 0.0, str(e)


import requests
import time

def check_connectivity(url):
    try:
        start_time = time.time()

        response = requests.get(url, timeout=10)

        end_time = time.time()

        return {
            "success": True,
            "status_code": response.status_code,
            "response_time": round((end_time - start_time) * 1000, 2),
            "response": response
        }

    except requests.exceptions.RequestException as e:
        return {
            "success": False,
            "error": str(e)
        }
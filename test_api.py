# test_api.py - checks your live API from your own laptop
# Usage:  python test_api.py https://your-service-name.onrender.com
import sys
import requests

BASE_URL = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else "http://127.0.0.1:8000"

sample = {"sepal_length": 5.1, "sepal_width": 3.5,
          "petal_length": 1.4, "petal_width": 0.2}

print("Testing:", BASE_URL + "/predict")
r = requests.post(BASE_URL + "/predict", json=sample, timeout=90)
print("Status code:", r.status_code)
print("Response:", r.json())

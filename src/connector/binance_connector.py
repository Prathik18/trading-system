import os
import time
import hmac
import hashlib
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://testnet.binance.vision"  

API_KEY = os.getenv("BINANCE_API_KEY")
SECRET_KEY = os.getenv("BINANCE_SECRET_KEY")

def _sign(params):
    query_string = '&'.join([f"{key}={val}" for key, val in params.items()])
    signature = hmac.new(
        SECRET_KEY.encode('utf-8'),
        query_string.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()
    return f"{query_string}&signature={signature}"

def get_account_info():
    endpoint = "/api/v3/account"
    timestamp = int(time.time() * 1000)
    params = {
        "timestamp": timestamp
    }
    url = f"{BASE_URL}{endpoint}?{_sign(params)}"
    headers = {
        "X-MBX-APIKEY": API_KEY
    }

    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        print("Error:", response.status_code, response.text)
        return None
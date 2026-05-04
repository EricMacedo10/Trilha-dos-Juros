import requests
import os
from dotenv import load_dotenv

script_dir = os.path.dirname(os.path.abspath(__file__))
env_path = os.path.join(script_dir, "..", "4_Automacao_IA", ".env")
load_dotenv(dotenv_path=env_path)

CLIENT_ID = os.getenv("HOTMART_CLIENT_ID")
CLIENT_SECRET = os.getenv("HOTMART_CLIENT_SECRET")
BASIC_AUTH = os.getenv("HOTMART_BASIC_AUTH")

def get_hotmart_token():
    url = f"https://api-sec-vlc.hotmart.com/security/oauth/token?grant_type=client_credentials&client_id={CLIENT_ID}&client_secret={CLIENT_SECRET}"
    headers = {"Content-Type": "application/json", "Authorization": BASIC_AUTH}
    try:
        response = requests.post(url, headers=headers)
        return response.json().get("access_token")
    except: return None

def test_fetch_balance(token):
    # Tentando um endpoint mais comum para afiliados: /payments/api/v1/balance
    url = "https://developers.hotmart.com/payments/api/v1/balance"
    headers = {"Authorization": f"Bearer {token}"}
    
    print(f"Buscando saldo em: {url}")
    response = requests.get(url, headers=headers)
    print(f"Status: {response.status_code}")
    print(f"Content Type: {response.headers.get('Content-Type')}")
    print(f"Body: {response.text[:500]}")

if __name__ == "__main__":
    tk = get_hotmart_token()
    if tk:
        test_fetch_balance(tk)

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

def list_affiliations(token):
    # Endpoint para listar produtos que o usuario e afiliado
    url = "https://developers.hotmart.com/affiliates/api/v1/affiliations"
    headers = {"Authorization": f"Bearer {token}"}
    
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            items = data.get('items', [])
            print(f"Encontrados {len(items)} produtos afiliados.")
            for item in items:
                prod = item.get('product', {})
                print(f"- {prod.get('name')} (ID: {prod.get('id')})")
        else:
            print(f"Erro {response.status_code}: {response.text}")
    except Exception as e:
        print(f"Erro: {e}")

if __name__ == "__main__":
    tk = get_hotmart_token()
    if tk:
        list_affiliations(tk)

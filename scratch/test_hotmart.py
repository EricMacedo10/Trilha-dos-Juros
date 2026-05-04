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
    """Obtém o token de acesso da Hotmart."""
    if not CLIENT_ID or not CLIENT_SECRET:
        print("[Erro] Chaves nao encontradas no .env")
        return None
        
    url = f"https://api-sec-vlc.hotmart.com/security/oauth/token?grant_type=client_credentials&client_id={CLIENT_ID}&client_secret={CLIENT_SECRET}"
    headers = {"Content-Type": "application/json", "Authorization": BASIC_AUTH}
    
    try:
        response = requests.post(url, headers=headers)
        response.raise_for_status()
        token_data = response.json()
        print("[Sucesso] Token Hotmart obtido.")
        return token_data.get("access_token")
    except Exception as e:
        print(f"[Erro] Falha ao obter token: {e}")
        return None

def test_fetch_sales(token):
    """Testa a busca de vendas (Sales History)."""
    if not token:
        return
    
    # Tentativa 1: Path /payments/
    url = "https://api-sec-vlc.hotmart.com/payments/api/v1/sales/history"
    headers = {"Content-Type": "application/json", "Authorization": f"Bearer {token}"}
    params = {"max_results": 5}
    
    print(f"Tentando endpoint: {url}")
    try:
        response = requests.get(url, headers=headers, params=params)
        if response.status_code == 200:
            sales_data = response.json()
            items = sales_data.get('items', [])
            print(f"[Sucesso] Conectado a API de Vendas. Itens: {len(items)}")
            return
        else:
            print(f"[Aviso] Status {response.status_code} no path /payments/")
    except Exception as e:
        print(f"[Erro] Erro no path /payments/: {e}")

    # Tentativa 2: Host developers.hotmart.com
    url = "https://developers.hotmart.com/payments/api/v1/sales/history"
    print(f"Tentando endpoint: {url}")
    try:
        response = requests.get(url, headers=headers, params=params)
        if response.status_code == 200:
            sales_data = response.json()
            items = sales_data.get('items', [])
            print(f"[Sucesso] Conectado a API de Vendas (Host Developers). Itens: {len(items)}")
        else:
            print(f"[Erro] Status {response.status_code} no host developers.hotmart.com")
            print(f"Response: {response.text}")
    except Exception as e:
        print(f"[Erro] Erro no host developers.hotmart.com: {e}")

if __name__ == "__main__":
    print("--- Teste de Integracao Hotmart ---")
    access_token = get_hotmart_token()
    if access_token:
        test_fetch_sales(access_token)

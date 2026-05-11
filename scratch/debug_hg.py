import requests
import json

def debug_hg_response():
    api_key = "cce1a3d7"
    url = f"https://api.hgbrasil.com/finance?key={api_key}"
    
    print(f"--- Debug HG Response ---")
    
    try:
        response = requests.get(url, timeout=10)
        if response.ok:
            data = response.json()
            print(json.dumps(data, indent=2))
        else:
            print(f"Erro HTTP: {response.status_code}")
    except Exception as e:
        print(f"Erro: {e}")

if __name__ == "__main__":
    debug_hg_response()

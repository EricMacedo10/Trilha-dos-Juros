import requests
import json
import os
from datetime import datetime

# Caminho para o banco de dados de produtos
PRODUCTS_JSON = '3_Front_End/monetizze_products.json'

def check_link(url):
    """Verifica se o link está ativo e não retorna erro 404/500."""
    try:
        # Usamos um User-Agent para simular um navegador e evitar bloqueios simples
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10, allow_redirects=True)
        
        # Se retornar 200 OK, o link está saudável
        if response.status_code == 200:
            return True, "Online"
        else:
            return False, f"Erro {response.status_code}"
    except Exception as e:
        return False, str(e)

def monitor_arsenal():
    print(f"[{datetime.now()}] Iniciando monitoramento do Arsenal do Conhecimento...")
    
    if not os.path.exists(PRODUCTS_JSON):
        print("Erro: Arquivo monetizze_products.json não encontrado.")
        return

    with open(PRODUCTS_JSON, 'r', encoding='utf-8') as f:
        data = json.load(f)

    changes_made = False
    
    # Categorias de produtos para verificar
    for category in ['books', 'courses']:
        for product in data.get(category, []):
            is_active, status_msg = check_link(product['link'])
            
            # Se o status mudou, atualizamos
            old_status = product.get('status', 'Online')
            new_status = 'Online' if is_active else 'Offline'
            
            if old_status != new_status:
                product['status'] = new_status
                product['last_check_msg'] = status_msg
                changes_made = True
                print(f"ALTERAÇÃO: {product['name']} agora está {new_status} ({status_msg})")
            else:
                print(f"OK: {product['name']} está {new_status}")

    if changes_made:
        data['last_guard_check'] = datetime.now().isoformat()
        with open(PRODUCTS_JSON, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        print("Banco de dados atualizado com novos status de disponibilidade.")
    else:
        print("Todos os links continuam estáveis. Nenhuma alteração necessária.")

if __name__ == "__main__":
    monitor_arsenal()

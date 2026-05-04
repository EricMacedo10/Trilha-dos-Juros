import requests
import json
import os
from datetime import datetime

# Caminho para o banco de dados de produtos unificado
PRODUCTS_JSON = '3_Front_End/arsenal_products.json'

def check_link(url):
    """Verifica se o link está ativo e não redireciona para domínios suspeitos/estacionados."""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10, allow_redirects=True)
        
        final_url = response.url.lower()
        content = response.text.lower()
        
        # Blacklist de termos de domínios expirados/estacionados (Nuclear Safety)
        suspicious_terms = ["godaddy", "hugedomains", "domain for sale", "comprar este dominio", "estacionado", "parked", "buy this domain"]
        
        if any(term in final_url for term in suspicious_terms) or any(term in content for term in suspicious_terms):
            return False, "Suspeito/Expirado"
            
        if response.status_code == 200:
            return True, "Online"
        else:
            return False, f"Erro {response.status_code}"
    except Exception as e:
        return False, f"Falha de Rede: {str(e)}"

def monitor_arsenal():
    print(f"[{datetime.now()}] Iniciando monitoramento do Arsenal do Conhecimento...")
    
    if not os.path.exists(PRODUCTS_JSON):
        print("Erro: Arquivo monetizze_products.json não encontrado.")
        return

    with open(PRODUCTS_JSON, 'r', encoding='utf-8') as f:
        data = json.load(f)

    changes_made = False
    
    # Monitorar lista única de produtos
    for product in data.get('products', []):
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

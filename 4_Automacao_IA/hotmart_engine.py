import requests
import os
import json
from datetime import datetime
from dotenv import load_dotenv

# Carregamento de segredos
script_dir = os.path.dirname(os.path.abspath(__file__))
env_path = os.path.join(script_dir, ".env")
load_dotenv(dotenv_path=env_path)

CLIENT_ID = os.getenv("HOTMART_CLIENT_ID")
CLIENT_SECRET = os.getenv("HOTMART_CLIENT_SECRET")
BASIC_AUTH = os.getenv("HOTMART_BASIC_AUTH")

# Configuração de Caminhos
OUTPUT_PATH = os.path.join(script_dir, "..", "3_Front_End", "hotmart_products.json")

def get_token():
    url = f"https://api-sec-vlc.hotmart.com/security/oauth/token?grant_type=client_credentials&client_id={CLIENT_ID}&client_secret={CLIENT_SECRET}"
    headers = {"Authorization": BASIC_AUTH}
    try:
        r = requests.post(url, headers=headers)
        return r.json().get("access_token")
    except Exception as e:
        print(f"   [hotmart_engine][get_token] Falha na autenticação OAuth: {e}")
        return None

def validate_link(url):
    """Verifica se o link está ativo e não redireciona para domínios suspeitos/estacionados."""
    try:
        # User-agent para evitar bloqueios simples de bot
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        r = requests.get(url, headers=headers, timeout=10, allow_redirects=True)
        
        final_url = r.url.lower()
        content = r.text.lower()
        
        # Blacklist de termos de domínios expirados/estacionados
        suspicious_terms = ["godaddy", "hugedomains", "domain for sale", "comprar este dominio", "estacionado", "parked"]
        
        if any(term in final_url for term in suspicious_terms) or any(term in content for term in suspicious_terms):
            print(f"   [ALERTA] Link suspeito detectado (Domínio Estacionado): {url}")
            return False
            
        return r.status_code == 200
    except Exception as e:
        print(f"   [hotmart_engine][validate_link] Falha de rede ao validar '{url}': {e}")
        return False

def sync_hotmart():
    print("[Hotmart Engine] Iniciando sincronização...")
    token = get_token()
    if not token:
        print("   [Erro] Falha na autenticação Hotmart.")
        return

    # No futuro, aqui puxaremos a lista via API /affiliations
    # Por enquanto, mantemos uma lista de 'curadoria' que o usuário enviou
    # mas validamos cada um antes de salvar.
    
    # Lista de curadoria enviada pelo usuário (Validada e Nomeada)
    pending_links = [
        {"name": "Educação Financeira na Prática", "url": "https://go.hotmart.com/T105686369H", "tag": "Finanças"},
        {"name": "Seu 1º Dólar na Prática", "url": "https://go.hotmart.com/L105686428U", "tag": "Renda Extra"},
        {"name": "Vendendo + Imóveis em 30 Dias", "url": "https://go.hotmart.com/H105686448D", "tag": "Vendas"},
        {"name": "Do Caos à Prosperidade", "url": "https://go.hotmart.com/Q105686529F", "tag": "Finanças"},
        {"name": "Viva sempre COM Dinheiro", "url": "https://go.hotmart.com/E105686547Q", "tag": "Finanças"},
        {"name": "Educação Financeira de Forma Legal", "url": "https://go.hotmart.com/L105686579L", "tag": "Finanças"},
        {"name": "Como Tirar Seu Nome da Restrição Interna", "url": "https://go.hotmart.com/B105686637E", "tag": "Dívidas"},
        {"name": "Planilha Completa de Investimentos", "url": "https://go.hotmart.com/T105686874L", "tag": "Ferramentas"},
        {"name": "Guia Prático: Renda com IA", "url": "https://go.hotmart.com/M105686888V", "tag": "Renda Extra"},
        {"name": "Renda Extra com Celular + Prompts IA", "url": "https://go.hotmart.com/X105686900B", "tag": "Renda Extra"}
    ]
    
    valid_products = []
    for p in pending_links:
        print(f" -> Validando: {p['name']}...")
        if validate_link(p['url']):
            valid_products.append(p)
            print("    [OK] Produto validado.")
        else:
            print(f"    [BLOQUEADO] {p['name']} descartado por questões de segurança/integridade.")

    # Salva o resultado
    data = {
        "last_update": datetime.now().isoformat(),
        "products": valid_products
    }
    
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        
    print(f"[Hotmart Engine] Sincronização concluída. {len(valid_products)} produtos ativos.")

if __name__ == "__main__":
    sync_hotmart()

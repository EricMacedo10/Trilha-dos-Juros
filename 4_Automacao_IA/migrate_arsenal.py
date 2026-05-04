import json
import os
from datetime import datetime

# Caminhos
MONETIZZE_JSON = '3_Front_End/monetizze_products.json'
HOTMART_JSON = '3_Front_End/hotmart_products.json'
UNIFIED_JSON = '3_Front_End/arsenal_products.json'

def migrate():
    print("[Arsenal Migration] Iniciando unificacao de produtos...")
    unified_products = []

    # 1. Migrar Monetizze
    if os.path.exists(MONETIZZE_JSON):
        with open(MONETIZZE_JSON, 'r', encoding='utf-8') as f:
            m_data = json.load(f)
            # Books
            for p in m_data.get('books', []):
                p['platform'] = 'Monetizze'
                p['category'] = 'E-book'
                p['icon'] = 'ph-book-open'
                p['status'] = p.get('status', 'Online')
                unified_products.append(p)
            # Courses
            for p in m_data.get('courses', []):
                p['platform'] = 'Monetizze'
                p['category'] = 'Treinamento'
                p['icon'] = 'ph-graduation-cap'
                p['status'] = p.get('status', 'Online')
                unified_products.append(p)

    # 2. Migrar Hotmart
    if os.path.exists(HOTMART_JSON):
        with open(HOTMART_JSON, 'r', encoding='utf-8') as f:
            h_data = json.load(f)
            for p in h_data.get('products', []):
                # Traduzir tags para categorias amigaveis
                cat_map = {
                    "Finanças": "Treinamento",
                    "Renda Extra": "Oportunidade",
                    "Vendas": "Estratégia",
                    "Dívidas": "Urgente",
                    "Ferramentas": "Ferramenta"
                }
                icon_map = {
                    "Finanças": "ph-chart-line-up",
                    "Renda Extra": "ph-currency-dollar",
                    "Vendas": "ph-handshake",
                    "Dívidas": "ph-shield-check",
                    "Ferramentas": "ph-wrench"
                }
                
                tag = p.get('tag', 'Curadoria')
                unified_products.append({
                    "id": p['url'].split('/')[-1],
                    "name": p['name'],
                    "price": p.get('price', 'Consultar'),
                    "rating": 5.0,
                    "link": p['url'],
                    "platform": "Hotmart",
                    "category": cat_map.get(tag, "Treinamento"),
                    "icon": icon_map.get(tag, "ph-lightning"),
                    "status": "Online"
                })

    # Salvar Unificado
    final_data = {
        "last_update": datetime.now().isoformat(),
        "total_active": len([p for p in unified_products if p['status'] == 'Online']),
        "products": unified_products
    }

    with open(UNIFIED_JSON, 'w', encoding='utf-8') as f:
        json.dump(final_data, f, indent=4, ensure_ascii=False)
    
    print(f"[Arsenal Migration] Sucesso! {len(unified_products)} produtos unificados.")

if __name__ == "__main__":
    migrate()

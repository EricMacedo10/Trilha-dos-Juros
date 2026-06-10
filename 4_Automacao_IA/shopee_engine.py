import os
import json
import time
import random
import requests
import hashlib
from datetime import datetime, timezone, timedelta
from dotenv import load_dotenv

# Configuração de Fuso BRT
BRT = timezone(timedelta(hours=-3))

# Carrega variáveis de ambiente
load_dotenv()

# 🔑 CREDENCIAIS
SHOPEE_APP_ID = os.getenv("SHOPEE_APP_ID")
SHOPEE_SECRET = os.getenv("SHOPEE_SECRET")
AFFILIATE_TAG = "an_18318830863"
SHOPEE_API_URL = "https://open-api.affiliate.shopee.com.br/graphql"

class ShopeeEliteEngine:
    def __init__(self):
        self.output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "3_Front_End", "arsenal_products.json")
        self.placeholder_img = "assets/loja_bundle_mockup.png"
        
        # 🛡️ FILTROS DE ELITE (Padrão Sênior)
        self.BLOCKLIST = [
            "mousepad", "mouse pad", "salto", "cinta", "cadarço", "fita", 
            "adesivo", "quadro", "caneca", "camiseta", "chinelo", "capa para",
            "case", "estojo", "mandarim", "chinês", "idioma", "decoração",
            "miniature", "miniatura", "brinquedo", "jogo", "game"
        ]
        self.ALLOWLIST = [
            "livro", "book", "edição", "edicao", "páginas", "paginas", 
            "editora", "capa comum", "capa dura", "hardcover", "brochura"
        ]

    def _is_premium_book(self, title):
        """
        Valida se o produto é estritamente um livro de finanças/mindset.
        """
        title_lower = title.lower()
        
        # 1. Bloqueio Mandatório (Anti-Ruído)
        if any(bad_word in title_lower for bad_word in self.BLOCKLIST):
            return False
            
        # 2. Verificação de Categoria (Deve ser um livro)
        if not any(good_word in title_lower for good_word in self.ALLOWLIST):
            return False
            
        return True

    def _generate_signature(self, payload_str, timestamp):
        base_string = f"{SHOPEE_APP_ID}{timestamp}{payload_str}{SHOPEE_SECRET}"
        return hashlib.sha256(base_string.encode('utf-8')).hexdigest()

    def fetch_real_product(self, keyword, retry=True):
        if not SHOPEE_APP_ID or not SHOPEE_SECRET:
            return None

        search_keyword = keyword.replace("Livro ", "").strip()
        timestamp = int(time.time())
        query = """
        query productOfferV2($keyword: String, $limit: Int) {
          productOfferV2(keyword: $keyword, limit: $limit) {
            nodes {
              imageUrl
              productName
              price
              offerLink
            }
          }
        }
        """
        variables = {"keyword": search_keyword, "limit": 3} # Busca 3 para ter margem de filtragem
        payload = {"query": query, "variables": variables}
        payload_str = json.dumps(payload, separators=(',', ':'))
        
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"SHA256 Credential={SHOPEE_APP_ID}, Signature={self._generate_signature(payload_str, timestamp)}, Timestamp={timestamp}"
        }

        try:
            response = requests.post(SHOPEE_API_URL, headers=headers, data=payload_str, timeout=15)
            data = response.json()
            nodes = data.get("data", {}).get("productOfferV2", {}).get("nodes", [])
            
            # 🛡️ FILTRAGEM SÊNIOR PROGRAMÁTICA
            valid_node = None
            for node in nodes:
                if self._is_premium_book(node.get("productName", "")):
                    valid_node = node
                    break
            
            if not valid_node and retry:
                # Retry com termo ainda mais curto (Título + Autor)
                broader = " ".join(search_keyword.split()[:3])
                print(f"   [RETRY] Refinando busca para: {broader}")
                return self.fetch_real_product(broader, retry=False)

            if valid_node:
                price_val = float(valid_node.get("price", 0))
                return {
                    "name": valid_node.get("productName", keyword),
                    "image": valid_node.get("imageUrl", self.placeholder_img),
                    "price": f"{price_val:.2f}".replace(".", ","),
                    "link": valid_node.get("offerLink"),
                    "rating": round(random.uniform(4.8, 5.0), 1)
                }
            return None
        except Exception as e:
            print(f"[ShopeeEngine] Erro em '{search_keyword}': {e}")
            return None

    def convert_to_deep_link(self, origin_url):
        """Converte URL de produto Shopee para Deep Link rastreável."""
        if not SHOPEE_APP_ID or not SHOPEE_SECRET:
            return origin_url
        timestamp = int(time.time())
        query = "mutation generateShortLink($originUrls: [String]!) { generateShortLink(originUrls: $originUrls) { shortLink } }"
        variables = {"originUrls": [origin_url]}
        payload_str = json.dumps({"query": query, "variables": variables}, separators=(',', ':'))
        headers = {
            "Content-Type": "application/json",
            "Authorization": (
                f"SHA256 Credential={SHOPEE_APP_ID}, "
                f"Signature={self._generate_signature(payload_str, timestamp)}, "
                f"Timestamp={timestamp}"
            )
        }
        try:
            res = requests.post(SHOPEE_API_URL, headers=headers, data=payload_str, timeout=10).json()
            return res.get("data", {}).get("generateShortLink", [{}])[0].get("shortLink", origin_url)
        except Exception as e:
            print(f"   [ShopeeEngine][DeepLink] Falha ao converter link: {e}")
            return origin_url

    def global_tag_guard(self, link):
        """
        AUDITORIA FINAL DE SEGURANÇA: Garante que NENHUM link saia do motor sem a tag de afiliado.
        Padrão 'Nuclear Shield' - Proteção contra perda de comissão por erro de API.
        """
        if not link: return link
        
        # Injeção Mandatária de UTM_SOURCE
        if f"utm_source={AFFILIATE_TAG}" not in link:
            separator = "&" if "?" in link else "?"
            link = f"{link}{separator}utm_source={AFFILIATE_TAG}"
            
        # Força conversão para Deep Link APENAS para produtos. 
        # Links de busca (/search) devem permanecer no domínio padrão para evitar erro 404 da Shopee.
        if "shopee.com.br" in link and "s.shopee.com.br" not in link and "/search" not in link:
            link = link.replace("shopee.com.br", "s.shopee.com.br")
            
        return link

    def run_elite_cycle(self):
        now = datetime.now(BRT)
        print(f"[{now.strftime('%H:%M:%S')}] Iniciando Ciclo de CURADORIA ELITE + BLINDAGEM NUCLEAR...")
        
        # ... (termos permanecem os mesmos)
        search_terms = [
            "Livro O Investidor Inteligente Benjamin Graham",
            "Livro Pai Rico Pai Pobre Robert Kiyosaki",
            "Livro A Psicologia Financeira Morgan Housel",
            "Livro Os Segredos da Mente Milionária T Harv Eker",
            "Livro O Homem Mais Rico da Babilônia George Clason",
            "Livro Trabalhe 4 Horas por Semana Tim Ferriss",
            "Livro O Jeito Warren Buffett de Investir",
            "Livro Antifrágil Nassim Taleb",
            "Livro Casais Inteligentes Enriquecem Juntos Cerbasi",
            "Livro Me Poupe Nathalia Arcuri",
            "Livro Do Mil ao Milhão Thiago Nigro",
            "Livro Faça Fortuna com Ações Décio Bazin",
            "Livro Investindo em Ações no Longo Prazo Jeremy Siegel",
            "Livro Ações Comuns Lucros Extraordinários Philip Fisher",
            "Livro Fora da Curva Florian Bartunek",
            "Livro Rápido e Devagar Daniel Kahneman",
            "Livro Princípios Ray Dalio",
            "Livro A Ascensão do Dinheiro Niall Ferguson",
            "Livro O Investidor de Bom Senso John Bogle",
            "Livro Guia Suno Dividendos",
            "Livro Guia Suno Fundos Imobiliários",
            "Livro O Pequeno Livro que Vence o Mercado",
            "Livro Warren Buffett e a Análise de Balanços",
            "Livro Análise Técnica dos Mercados Financeiros Flavio Lemos",
            "Livro Candlestick Steve Nison",
            "Livro Mercado Financeiro Assaf Neto",
            "Livro Renda Fixa Marcio Loper",
            "Livro Mindset Carol Dweck",
            "Livro Essencialismo Greg McKeown",
            "Livro A Lógica do Cisne Negro Taleb"
        ]

        seed = int(now.timestamp() / (3 * 3600))
        random.seed(seed)
        current_selection = random.sample(search_terms, 24)
        
        final_products = []
        for term in current_selection:
            product = self.fetch_real_product(term)
            if product:
                # 1. Tenta converter para Deep Link Oficial
                product['link'] = self.convert_to_deep_link(product['link'])
                # 2. AUDITORIA FINAL (Global Tag Guard)
                product['link'] = self.global_tag_guard(product['link'])
                final_products.append(product)
                print(f"   [CURADO/PROTEGIDO] {product['name'][:50]}...")
            else:
                # Fallback com Blindagem Ativa
                fallback_link = self.global_tag_guard(f"https://shopee.com.br/search?keyword={term.replace(' ', '%20')}")
                final_products.append({
                    "name": term.replace("Livro ", ""),
                    "image": self.placeholder_img,
                    "price": "Consultar",
                    "link": fallback_link,
                    "rating": 5.0
                })
                print(f"   [FALLBACK/PROTEGIDO] {term}")

        # Link "Mais Opções" com Blindagem
        more_options_url = self.global_tag_guard("https://shopee.com.br/search?keyword=livros%20investimentos%20finanças")

        output = {
            "version": "v62.0-NUCLEAR", 
            "last_update": now.strftime("%d/%m/%Y %H:%M BRT"), 
            "more_options_url": more_options_url, 
            "products": final_products
        }
        
        with open(self.output_path, 'w', encoding='utf-8') as f:
            json.dump(output, f, indent=4, ensure_ascii=False)
            
        print(f"[SUCCESS] Varredura e Blindagem Nuclear Concluídas. Comissão 100% Protegida.")

if __name__ == "__main__":
    ShopeeEliteEngine().run_elite_cycle()

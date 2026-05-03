import requests
from bs4 import BeautifulSoup
import json
import os
import re
from datetime import datetime

def scrape_dividends():
    url = "https://investidor10.com.br/acoes/dividendos/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
        "Accept-Language": "pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7"
    }

    try:
        response = requests.get(url, headers=headers, timeout=20)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')

        dividend_items = []
        
        # Encontra todas as linhas da tabela que possuem o atributo ticker-name
        rows = soup.select('tr[ticker-name]')
        
        if not rows:
            rows = soup.select('table tbody tr')

        for row in rows:
            try:
                # Ticker
                ticker_el = row.select_one('.ticker-name')
                if not ticker_el: continue
                ticker = ticker_el.get_text(strip=True)
                
                # Empresa
                company_el = row.select_one('.company-name')
                empresa = company_el.get_text(strip=True) if company_el else "N/A"
                
                # Células de dados
                tds = row.find_all('td')
                if len(tds) < 4: continue
                
                # Data COM
                data_com_el = tds[1].select_one('.table-field')
                data_com = data_com_el.get_text(strip=True) if data_com_el else "N/A"
                
                # Data Pagamento
                pagamento_el = tds[2].select_one('.table-field')
                pagamento = pagamento_el.get_text(strip=True) if pagamento_el else "N/A"
                
                # Valor - Buscando especificamente o span com o preço
                valor_el = row.select_one('.payment-price')
                valor_raw = valor_el.get_text(strip=True) if valor_el else "R$ 0,00"
                
                # Tipo - Buscando na coluna correspondente
                tipo_raw = "Dividendos"
                if len(tds) > 4:
                    tipo_raw = tds[4].get_text(strip=True)
                
                # --- LÓGICA DE LIMPEZA E SEPARAÇÃO ---
                # Às vezes o Investidor10 concatena o Tipo e o Valor na mesma coluna ou span.
                # Ex: "DividendosR$ 0,49"
                
                full_text = f"{tipo_raw} {valor_raw}"
                
                # Regex para encontrar o padrão de moeda (R$ X,XX)
                price_match = re.search(r'R\$\s*\d+,\d+', full_text)
                valor = price_match.group(0) if price_match else valor_raw
                
                # Limpa o tipo removendo o valor se ele estiver lá
                tipo = re.sub(r'R\$\s*\d+,\d+', '', tipo_raw).strip()
                if not tipo: tipo = "Dividendos"
                
                # Padronização de nomes de tipos comuns
                if "JSCP" in tipo.upper() or "JUROS" in tipo.upper():
                    tipo = "JCP"
                elif "DIVIDENDO" in tipo.upper():
                    tipo = "Dividendos"

                dividend_items.append({
                    "ticker": ticker,
                    "empresa": empresa,
                    "data_com": data_com,
                    "pagamento": pagamento,
                    "tipo": tipo,
                    "valor": valor
                })
            except Exception as e:
                print(f"Erro ao processar linha: {e}")
                continue

        # Data de atualização
        data = {
            "last_update": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "items": dividend_items[:40]
        }

        # Salva o JSON
        output_path = os.path.join("3_Front_End", "dividend_data.json")
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        
        print(f"Sucesso: {len(dividend_items)} dividendos capturados e corrigidos.")
        return True

    except Exception as e:
        print(f"Falha crítica no scraping: {e}")
        return False

if __name__ == "__main__":
    scrape_dividends()

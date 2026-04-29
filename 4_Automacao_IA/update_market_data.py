import requests
import json
import os
from dotenv import load_dotenv

# Carrega variáveis do .env
load_dotenv()

def update_hg_data():
    # Chave encontrada no ticker.js (Plano do Usuário)
    API_KEY = os.getenv("HG_API_KEY", "")
    URL = f"https://api.hgbrasil.com/finance?key={API_KEY}"

    print("[Trilha dos Juros] Buscando cotacoes reais via HG Brasil...")

    try:
        response = requests.get(URL, timeout=15)
        response.raise_for_status()
        data = response.json()

        # Busca de FIIs Individuais (Plano restrito a 1 símbolo por requisição)
        tickers = ["MXRF11", "HGLG11", "XPML11", "BTLG11", "KNCR11"]
        data["results"]["fii_quotes"] = {}
        
        for ticker in tickers:
            try:
                STOCKS_URL = f"https://api.hgbrasil.com/finance/stock_price?key={API_KEY}&symbol={ticker}"
                stocks_res = requests.get(STOCKS_URL, timeout=10)
                if stocks_res.ok:
                    stocks_data = stocks_res.json()
                    if "results" in stocks_data and ticker in stocks_data["results"]:
                        data["results"]["fii_quotes"][ticker] = stocks_data["results"][ticker]
                        print(f"   - {ticker} sincronizado.")
            except Exception as se:
                print(f"   - Falha ao buscar {ticker}: {se}")
        
        print(f"[Trilha dos Juros] Total de {len(data['results']['fii_quotes'])} FIIs sincronizados.")

        # Caminho para salvar no Front-End
        script_dir = os.path.dirname(os.path.abspath(__file__))
        dest_path = os.path.abspath(os.path.join(script_dir, "..", "3_Front_End", "hg.json"))

        with open(dest_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

        print(f"Sucesso! Dados de mercado atualizados em: {dest_path}")
        
        # Mostra alguns valores para conferência
        res = data.get("results", {})
        usd = res.get("currencies", {}).get("USD", {})
        ibov = res.get("stocks", {}).get("IBOVESPA", {})
        print(f"Dolar: R$ {usd.get('buy')} | Ibov: {ibov.get('points')} pts")

    except Exception as e:
        print(f"Erro ao atualizar dados: {e}")

if __name__ == "__main__":
    update_hg_data()

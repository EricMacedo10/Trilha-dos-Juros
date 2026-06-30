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

        # Busca de Ativos Estratégicos (FIIs e Blue Chips)
        # O plano Member permite busca individualizada. Incluindo PETR4, VALE3 e ITUB4 para unificar preços.
        tickers = ["MXRF11", "HGLG11", "XPML11", "BTLG11", "KNCR11", "PETR4", "VALE3", "ITUB4"]
        data["results"]["fii_quotes"] = {}
        
        def _fetch_local(ticker):
            try:
                STOCKS_URL = f"https://api.hgbrasil.com/finance/stock_price?key={API_KEY}&symbol={ticker}"
                stocks_res = requests.get(STOCKS_URL, timeout=10)
                if stocks_res.ok:
                    stocks_data = stocks_res.json()
                    if "results" in stocks_data and ticker in stocks_data["results"]:
                        return ticker, stocks_data["results"][ticker]
            except Exception as se:
                print(f"   - Falha ao buscar {ticker}: {se}")
            return ticker, None

        import concurrent.futures
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as executor:
            futures = [executor.submit(_fetch_local, t) for t in tickers]
            for future in concurrent.futures.as_completed(futures):
                t, res_data = future.result()
                if res_data:
                    data["results"]["fii_quotes"][t] = res_data
                    print(f"   - {t} sincronizado.")
        
        print(f"[Trilha dos Juros] Total de {len(data['results']['fii_quotes'])} FIIs sincronizados.")

        # --- APLICAÇÃO DO PROTOCOLO DE VERDADE MONETÁRIA (ADR-028) ---
        # --- APLICAÇÃO DO PROTOCOLO DE VERDADE MONETÁRIA (ADR-028) ---
        script_dir = os.path.dirname(os.path.abspath(__file__))
        macro_path = os.path.join(script_dir, "macro_context.json")
        
        if os.path.exists(macro_path):
            try:
                with open(macro_path, "r", encoding="utf-8") as f:
                    macro = json.load(f)
                    
                    # --- NOVO PADRÃO: CHAVES NA RAIZ (Sincronizado com macro_context.json) ---
                    selic_override = macro.get("selic_override")
                    cdi_override = macro.get("cdi_override")
                    
                    if selic_override is not None:
                        new_selic = float(selic_override)
                        if "taxes" in data["results"]:
                            data["results"]["taxes"][0]["selic"] = new_selic
                            print(f"   [OVERRIDE] Selic forçada para {new_selic}% conforme macro_context.")
                    
                    if cdi_override is not None:
                        new_cdi = float(cdi_override)
                        if "taxes" in data["results"]:
                            data["results"]["taxes"][0]["cdi"] = new_cdi
                            print(f"   [OVERRIDE] CDI forçado para {new_cdi}% conforme macro_context.")
            except Exception as me:
                print(f"   [AVISO] Falha ao aplicar overrides do macro_context: {me}")

        # Caminho para salvar no Front-End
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

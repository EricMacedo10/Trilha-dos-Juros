import requests
import os
from dotenv import load_dotenv

load_dotenv()

def test_hg_connection():
    api_key = os.getenv("HG_API_KEY")
    url = f"https://api.hgbrasil.com/finance?key={api_key}"
    
    print(f"--- Iniciando Teste de Conexão HG Brasil ---")
    print(f"Chave utilizada: {api_key}")
    print(f"URL de teste: {url}")
    
    try:
        response = requests.get(url, timeout=10)
        print(f"Status HTTP: {response.status_code}")
        
        if response.ok:
            data = response.json()
            print("\n--- Resumo dos Dados Recebidos ---")
            print(f"Sucesso na Chave (valid_key): {data.get('valid_key')}")
            
            if 'results' in data:
                res = data['results']
                currencies = res.get('currencies', {})
                usd = currencies.get('USD', {})
                print(f"Dólar: R$ {usd.get('buy')} (Variação: {usd.get('variation')}%)")
                
                stocks = res.get('stocks', {})
                ibov = stocks.get('IBOVESPA', {})
                print(f"Ibovespa: {ibov.get('points')} pts (Variação: {ibov.get('variation')}%)")
                
                # Teste específico para FIIs (Stock Price)
                ticker = "MXRF11"
                stock_url = f"https://api.hgbrasil.com/finance/stock_price?key={api_key}&symbol={ticker}"
                print(f"\n--- Testando Endpoint de Ações/FIIs ({ticker}) ---")
                s_res = requests.get(stock_url, timeout=10)
                if s_res.ok:
                    s_data = s_res.json()
                    if "results" in s_data and ticker in s_data["results"]:
                        asset = s_data["results"][ticker]
                        print(f"Ativo: {asset.get('symbol')} | Preço: R$ {asset.get('price')}")
                    else:
                        print(f"Erro nos dados de retorno para {ticker}: {s_data}")
                else:
                    print(f"Erro HTTP no endpoint de ações: {s_res.status_code}")
            else:
                print("ERRO: Resposta não contém o campo 'results'.")
                print(f"Conteúdo bruto: {data}")
        else:
            print(f"ERRO de conexão: {response.text}")
            
    except Exception as e:
        print(f"EXCEÇÃO durante o teste: {e}")

if __name__ == "__main__":
    test_hg_connection()

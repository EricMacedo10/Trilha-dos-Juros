import requests

def test_hg_connection_hardcoded():
    api_key = "cce1a3d7"
    url = f"https://api.hgbrasil.com/finance?key={api_key}"
    
    print(f"--- Iniciando Teste de Conexão HG Brasil (Hardcoded) ---")
    print(f"Chave utilizada: {api_key}")
    
    try:
        response = requests.get(url, timeout=10)
        print(f"Status HTTP: {response.status_code}")
        
        if response.ok:
            data = response.json()
            print(f"valid_key: {data.get('valid_key')}")
            
            if data.get('valid_key') is False:
                print("ERRO: A API HG Brasil recusou a chave. Verifique se o domínio trilhadosjuros.com.br é obrigatório para esta chave ou se ela expirou.")
            
            if 'results' in data:
                res = data['results']
                usd = res.get('currencies', {}).get('USD', {})
                print(f"Dólar: R$ {usd.get('buy')}")
                
                # Teste Stock
                ticker = "MXRF11"
                stock_url = f"https://api.hgbrasil.com/finance/stock_price?key={api_key}&symbol={ticker}"
                s_res = requests.get(stock_url, timeout=10)
                s_data = s_res.json()
                print(f"FII {ticker}: {s_data.get('results', {}).get(ticker, {}).get('price')}")
                print(f"Valid Key (Stock): {s_data.get('valid_key')}")
        else:
            print(f"Erro na requisição: {response.status_code}")
    except Exception as e:
        print(f"Erro: {e}")

if __name__ == "__main__":
    test_hg_connection_hardcoded()

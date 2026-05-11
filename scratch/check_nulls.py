import requests

def check_specifics():
    api_key = "cce1a3d7"
    url = f"https://api.hgbrasil.com/finance?key={api_key}"
    
    res = requests.get(url).json()
    results = res.get('results', {})
    
    usd = results.get('currencies', {}).get('USD', {})
    eur = results.get('currencies', {}).get('EUR', {})
    ibov = results.get('stocks', {}).get('IBOVESPA', {})
    
    print(f"USD Buy: {usd.get('buy')} | Var: {usd.get('variation')}")
    print(f"EUR Buy: {eur.get('buy')} | Var: {eur.get('variation')}")
    print(f"IBOV Points: {ibov.get('points')} | Var: {ibov.get('variation')}")
    
    if usd.get('buy') is None:
        print("!!! ALERTA: USD.buy está NULO !!!")
    if ibov.get('points') is None:
        print("!!! ALERTA: IBOVESPA.points está NULO !!!")

if __name__ == "__main__":
    check_specifics()

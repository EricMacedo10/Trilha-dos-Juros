import requests
import json
import os
from dotenv import load_dotenv

# Carrega variáveis (local)
load_dotenv()

class MonetizzeService:
    def __init__(self, consumer_key=None):
        self.base_url = "https://api.monetizze.com.br/2.1"
        self.consumer_key = consumer_key or os.getenv("MONETIZZE_KEY")
        self.token = None

    def authenticate(self):
        """Autentica na API e obtém o token de acesso (válido por 15 min)"""
        if not self.consumer_key:
            return False, "Consumer Key não configurada."

        url = f"{self.base_url}/token"
        headers = {"X_CONSUMER_KEY": self.consumer_key}
        
        try:
            response = requests.get(url, headers=headers, timeout=10)
            if response.status_code == 200:
                data = response.json()
                self.token = data.get("token")
                return True, "Autenticado com sucesso."
            else:
                return False, f"Erro na autenticação: {response.status_code} - {response.text}"
        except Exception as e:
            return False, f"Falha na conexão: {str(e)}"

    def get_products(self):
        """Lista os produtos vinculados à conta"""
        if not self.token:
            success, msg = self.authenticate()
            if not success: return []

        url = f"{self.base_url}/products"
        headers = {"token": self.token}
        
        try:
            response = requests.get(url, headers=headers, timeout=15)
            if response.status_code == 200:
                return response.json().get("data", [])
            return []
        except Exception as e:
            print(f"   [monetizze_engine][get_products] Falha de rede na API Monetizze: {e}")
            return []

if __name__ == "__main__":
    # Teste rápido de conexão
    # Para rodar, defina a variável de ambiente MONETIZZE_KEY
    key_to_test = os.getenv("MONETIZZE_KEY", "") 
    service = MonetizzeService(key_to_test)
    
    print("[Trilha dos Juros] Testando conexão com Monetizze...")
    success, message = service.authenticate()
    print(f"Status: {message}")
    
    if success:
        products = service.get_products()
        print(f"Sucesso! Encontrados {len(products)} produtos na sua conta.")
        for p in products:
            print(f" - [{p.get('id')}] {p.get('nome')}")

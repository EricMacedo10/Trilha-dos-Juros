import os
import json
import requests
from datetime import datetime
from dotenv import load_dotenv
from firecrawl import FirecrawlApp
from openai import OpenAI

# Configurações do Ambiente
load_dotenv()

# Inicializa Provedores
FIRECRAWL_KEY = os.getenv("FIRECRAWL_API_KEY")
DEEPSEEK_KEY = os.getenv("DEEPSEEK_API_KEY")

# Configura DeepSeek como fallback de processamento (Arquitetura Senior)
deepseek_client = None
if DEEPSEEK_KEY:
    deepseek_client = OpenAI(api_key=DEEPSEEK_KEY, base_url="https://api.deepseek.com")

def scrape_firecrawl(url, schema):
    """Tenta extração via Firecrawl (Provedor Primário)."""
    if not FIRECRAWL_KEY:
        print("-> Firecrawl Key não encontrada. Pulando...")
        return None
        
    firecrawl_app = FirecrawlApp(api_key=FIRECRAWL_KEY)
    try:
        print("-> Tentando Firecrawl (Modo Extract)...")
        extract_result = firecrawl_app.scrape_url(
            url, 
            params={
                'formats': ['extract'],
                'extract': {
                    'schema': schema,
                    'prompt': "Extraia os 4 eventos de ALTO IMPACTO (3 estrelas/touros) de HOJE. Traduza os nomes dos eventos para Português. Capture os valores de 'Actual' na coluna 'atual'. Se não houver valor atual, use '---'."
                }
            }
        )
        return extract_result.get('extract', {})
    except Exception as e:
        error_msg = str(e)
        if "Insufficient credits" in error_msg or "Payment Required" in error_msg:
            print("! Alerta: Creditos do Firecrawl esgotados. Ativando Fallback DeepSeek...")
        else:
            print(f"ERRO no Firecrawl: {e}")
        return None

def scrape_fallback_deepseek(url):
    """Protocolo Nuclear Safety: Fetch via Requests + Extração via DeepSeek (R1/Chat)."""
    if not deepseek_client:
        print("-> DeepSeek Client não inicializado. Fallback impossível.")
        return None

    try:
        print("-> Iniciando Fallback: Requests + DeepSeek Reasoner...")
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        response = requests.get(url, headers=headers, timeout=15)
        if response.status_code != 200:
            print(f"-> Erro ao baixar página (Status {response.status_code})")
            return None

        html_content = response.text
        start_idx = html_content.find('id="economicCalendarData"')
        if start_idx != -1:
            html_content = html_content[start_idx:start_idx + 250000] # Buffer maior para o DeepSeek

        prompt = f"""
        Você é um extrator de dados financeiros de elite. Abaixo está o HTML de um calendário econômico.
        Sua missão é extrair os 4 eventos de MAIOR IMPACTO (High Impact) de HOJE.
        Retorne APENAS um JSON no formato:
        {{
          "events": [
            {{
              "time": "HH:MM",
              "country": "Nome do País",
              "event": "Nome do Evento traduzido para Português",
              "atual": "Valor 'Actual' (ou '---')",
              "proj": "Valor 'Forecast' (ou '---')",
              "prev": "Valor 'Previous' (ou '---')"
            }}
          ]
        }}
        HTML:
        {html_content}
        """
        
        response = deepseek_client.chat.completions.create(
            model="deepseek-chat", # Usamos chat para extração rápida e precisa
            messages=[
                {"role": "system", "content": "Você é um extrator JSON preciso."},
                {"role": "user", "content": prompt},
            ],
            stream=False
        )
        
        text_response = response.choices[0].message.content.strip()
        
        # Limpeza de markdown
        if "```json" in text_response:
            text_response = text_response.split("```json")[1].split("```")[0]
        elif "```" in text_response:
            text_response = text_response.split("```")[1].split("```")[0]
            
        return json.loads(text_response)
    except Exception as e:
        print(f"ERRO no Fallback DeepSeek: {e}")
        return None

def main():
    print("[Radar Precision Engine] Atualizando dados...")
    url = "https://www.investing.com/economic-calendar"
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.abspath(os.path.join(script_dir, "..", "3_Front_End", "radar_data.json"))

    schema = {
        "type": "object",
        "properties": {
            "events": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "time": {"type": "string"},
                        "country": {"type": "string"},
                        "event": {"type": "string"},
                        "impact": {"type": "string"},
                        "atual": {"type": "string"},
                        "proj": {"type": "string"},
                        "prev": {"type": "string"}
                    },
                    "required": ["time", "event", "atual"]
                }
            }
        }
    }

    # 1. Tenta Firecrawl
    radar_data = scrape_firecrawl(url, schema)
    
    # 2. Se falhar, tenta DeepSeek
    if not radar_data:
        radar_data = scrape_fallback_deepseek(url)
        
    if radar_data and "events" in radar_data:
        current_date_short = datetime.now().strftime("%d/%m")
        for ev in radar_data["events"]:
            ev["date"] = current_date_short
            ev["impact"] = "High"
            
        radar_data["last_update"] = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(radar_data, f, ensure_ascii=False, indent=2)
        
        print(f"Sucesso! Radar atualizado via DeepSeek: {output_path}")
    else:
        print("! AVISO: Falha total na extração (Firecrawl & DeepSeek).")
        if os.path.exists(output_path):
            print("-> Protocolo Nuclear Safety: Mantendo dados anteriores.")
        else:
            print("ERRO CRÍTICO: Nenhum dado disponível.")
            import sys
            sys.exit(1)

if __name__ == "__main__":
    main()

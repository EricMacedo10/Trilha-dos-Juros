import os
import json
from datetime import datetime
from dotenv import load_dotenv
from curl_cffi import requests as cffi_requests
from openai import OpenAI

# Configurações do Ambiente
load_dotenv()

DEEPSEEK_KEY = os.getenv("DEEPSEEK_API_KEY")

deepseek_client = None
if DEEPSEEK_KEY:
    deepseek_client = OpenAI(api_key=DEEPSEEK_KEY, base_url="https://api.deepseek.com")

def scrape_deepseek(url):
    """Extração Principal usando TLS Impersonation + DeepSeek (R1/Chat)."""
    if not deepseek_client:
        print("-> DeepSeek Client não inicializado. Extração impossível.")
        return None

    try:
        print("-> Acessando Investing.com via curl_cffi (Chrome Impersonation)...")
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        
        # Bypass Cloudflare fingindo ser Chrome v120
        response = cffi_requests.get(url, headers=headers, impersonate="chrome", timeout=15)
        
        if response.status_code != 200:
            print(f"-> Erro ao baixar página (Status {response.status_code})")
            return None

        html_content = response.text
        start_idx = html_content.find('id="economicCalendarData"')
        if start_idx != -1:
            html_content = html_content[start_idx:start_idx + 250000] # Buffer maior para o DeepSeek
        else:
            print("! AVISO: Tabela do calendário não encontrada no HTML.")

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
        
        print("-> Chamando DeepSeek para processar o HTML...")
        response = deepseek_client.chat.completions.create(
            model="deepseek-chat", # Usamos chat para extração rápida e barata
            messages=[
                {"role": "system", "content": "Você é um extrator JSON preciso."},
                {"role": "user", "content": prompt},
            ],
            stream=False,
            response_format={"type": "json_object"}
        )
        
        text_response = response.choices[0].message.content.strip()
        
        # Limpeza de markdown por precaução, mesmo usando json_object
        if "```json" in text_response:
            text_response = text_response.split("```json")[1].split("```")[0]
        elif "```" in text_response:
            text_response = text_response.split("```")[1].split("```")[0]
            
        return json.loads(text_response)
    except Exception as e:
        print(f"ERRO no DeepSeek Engine: {e}")
        return None

def main():
    print("[Radar Precision Engine] Atualizando dados (Arquitetura 100% Gratuita)...")
    url = "https://www.investing.com/economic-calendar"
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.abspath(os.path.join(script_dir, "..", "3_Front_End", "radar_data.json"))

    # Extração Direta DeepSeek
    radar_data = scrape_deepseek(url)
        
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
        print("! AVISO: Falha total na extração do Radar.")
        if os.path.exists(output_path):
            print("-> Protocolo Nuclear Safety: Mantendo dados anteriores.")
        else:
            print("ERRO CRÍTICO: Nenhum dado disponível.")
            import sys
            sys.exit(1)

if __name__ == "__main__":
    main()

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
        html_content = None
        
        # Motor Primário: curl_cffi (Custo Zero)
        print("-> [Motor 1] Tentando curl_cffi (Chrome Impersonation)...")
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}
        try:
            response = cffi_requests.get(url, headers=headers, impersonate="chrome", timeout=15)
            if response.status_code == 200:
                html_content = response.text
                print("   [Motor 1] Sucesso!")
            else:
                print(f"   [Motor 1] Falha (Status {response.status_code})")
        except Exception as e:
            print(f"   [Motor 1] Exceção: {e}")

        # Motor Secundário: Jina Reader API (Custo Zero)
        if not html_content:
            print("-> [Motor 2] Tentando Jina Reader API...")
            try:
                jina_url = f"https://r.jina.ai/{url}"
                jina_key = os.getenv("JINA_API_KEY", "jina_61013a704d6443758e38d072b80be883EoNiJS7GXI3cHnUFoHMlia5fwt4j")
                jina_headers = {"Authorization": f"Bearer {jina_key}"} if jina_key else {}
                res_jina = cffi_requests.get(jina_url, headers=jina_headers, timeout=20)
                if res_jina.status_code == 200:
                    html_content = res_jina.text
                    print("   [Motor 2] Sucesso via Jina Reader!")
                else:
                    print(f"   [Motor 2] Falha (Status {res_jina.status_code})")
            except Exception as e:
                print(f"   [Motor 2] Exceção: {e}")

        # Motor Terciário: Firecrawl (Lifeboat)
        if not html_content:
            print("-> [Motor 3] Tentando Firecrawl (Lifeboat)...")
            try:
                fc_key = os.getenv("FIRECRAWL_API_KEY")
                if fc_key:
                    import requests
                    fc_url = "https://api.firecrawl.dev/v1/scrape"
                    payload = {"url": url, "formats": ["markdown"]}
                    headers_fc = {"Authorization": f"Bearer {fc_key}", "Content-Type": "application/json"}
                    res_fc = requests.post(fc_url, json=payload, headers=headers_fc, timeout=30)
                    if res_fc.status_code == 200:
                        data = res_fc.json()
                        html_content = data.get("data", {}).get("markdown", "")
                        print("   [Motor 3] Sucesso via Firecrawl!")
                    else:
                        print(f"   [Motor 3] Falha (Status {res_fc.status_code})")
                else:
                    print("   [Motor 3] Ignorado (FIRECRAWL_API_KEY não configurada no .env)")
            except Exception as e:
                print(f"   [Motor 3] Exceção: {e}")

        if not html_content:
            print("-> ❌ Falha catastrófica: Todos os 3 motores de extração falharam.")
            return None

        # Otimiza o buffer para economizar tokens
        if 'id="economicCalendarData"' in html_content:
            start_idx = html_content.find('id="economicCalendarData"')
            html_content = html_content[start_idx:start_idx + 250000]
        else:
            html_content = html_content[:250000] # Limita tamanho do Markdown

        prompt = f"""
        Você é um extrator de dados financeiros de elite. Abaixo está o conteúdo extraído (HTML ou Markdown) de um calendário econômico.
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
        CONTEÚDO:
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

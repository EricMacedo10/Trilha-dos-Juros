import os
import re
import json
from datetime import datetime

def auto_increment_version():
    """
    Escaneia os arquivos HTML principais e incrementa o parâmetro ?v=XX
    baseado na versão mais alta encontrada, garantindo sincronia total.
    """
    script_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.abspath(os.path.join(script_dir, ".."))
    front_dir = os.path.join(root_dir, "3_Front_End")
    
    html_files = [
        "index.html", "loja.html", "sobre.html", "privacidade.html", "termos.html",
        "artigos.html", "artigo-cdi.html", "artigo-juros-compostos.html", "artigo-orcamento.html"
    ]
    
    current_version = 0
    version_pattern = re.compile(r'\?v=(\d+)')

    # 1. Encontrar a versão mais alta atual
    for file_name in html_files:
        file_path = os.path.join(front_dir, file_name)
        if not os.path.exists(file_path): continue
        
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            matches = version_pattern.findall(content)
            for m in matches:
                current_version = max(current_version, int(m))
    
    new_version = current_version + 1
    print(f"-> Versão atual detectada: v={current_version}")
    print(f"-> Nova versão definida: v={new_version}")

    # 2. Aplicar a nova versão em todos os arquivos
    for file_name in html_files:
        file_path = os.path.join(front_dir, file_name)
        if not os.path.exists(file_path): continue
        
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Substitui todas as ocorrências de ?v=XX pela nova versão
        new_content = version_pattern.sub(f"?v={new_version}", content)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        print(f"   [OK] {file_name} atualizado para v={new_version}")

    # 3. Atualizar o Service Worker se houver mudança de versão (Opcional, mas sênior)
    sw_path = os.path.join(front_dir, "sw.js")
    if os.path.exists(sw_path):
        with open(sw_path, 'r', encoding='utf-8') as f:
            sw_content = f.read()
        
        # Procura por CACHE_NAME = 'trilha-juros-vX'
        sw_version_pattern = re.compile(r"CACHE_NAME = 'trilha-juros-v(\d+)'")
        sw_match = sw_version_pattern.search(sw_content)
        if sw_match:
            sw_version = int(sw_match.group(1))
            # Só incrementa o SW a cada 5 versões do front para não forçar cache download pesado toda hora,
            # ou incrementa sempre. Vamos seguir a lógica do front para ser "Nuclear Safety".
            new_sw_version = sw_version + 1
            new_sw_content = sw_version_pattern.sub(f"CACHE_NAME = 'trilha-juros-v{new_sw_version}'", sw_content)
            
            with open(sw_path, 'w', encoding='utf-8') as f:
                f.write(new_sw_content)
            print(f"   [OK] sw.js atualizado para trilha-juros-v{new_sw_version}")

if __name__ == "__main__":
    print("[Auto-Versioning] Iniciando sincronização de cache...")
    auto_increment_version()
    print("[Auto-Versioning] Sincronização concluída com sucesso.")

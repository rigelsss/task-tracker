import json
import sys

ARQUIVO = "tasks.json"

def carregar_tarefas() -> list:
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            tarefas = json.load(arquivo)
            return tarefas
        
    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print(f"Erro: {ARQUIVO} está corrompido.")
        sys.exit(1)
        



def salvar_tarefas(tarefas: list) -> None:
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(tarefas, arquivo, indent=4, ensure_ascii=False)
    

import json
import sys

ARQUIVO = "tasks.json"
CAMPOS_OBRIGATORIOS = ["id", "description", "status", "createdAt", "updatedAt"]


def carregar_tarefas() -> list:
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            tarefas = json.load(arquivo)
                    
    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print(f"Erro: {ARQUIVO} está corrompido.")
        sys.exit(1)
    
    if not isinstance(tarefas, list):
        print(f"Erro: {ARQUIVO} está com formato inválido.")
        sys.exit(1)
    
    for tarefa in tarefas:
        if not isinstance(tarefa, dict):
            print(f"Erro: {ARQUIVO} está com formato inválido.")
            sys.exit(1)
            
        for campo in CAMPOS_OBRIGATORIOS:
            if campo not in tarefa:
                print(f"Erro: {ARQUIVO} está com formato inválido.")
                sys.exit(1)
    
    
    return tarefas




def salvar_tarefas(tarefas: list) -> None:
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(tarefas, arquivo, indent=4, ensure_ascii=False)
    

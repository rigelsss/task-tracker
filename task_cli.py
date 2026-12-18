import sys
from armazenamento import carregar_tarefas, salvar_tarefas
from tarefa import Tarefa
from datetime import datetime

def proximo_id(tarefas):
    ids = []
    if not tarefas:
        return 1
    
    for tarefa in tarefas:
        ids.append(tarefa["id"])
    max_id = max(ids)
        
    return max_id + 1

def adicionar(descricao):
    tarefas = carregar_tarefas()
    novo_id = proximo_id(tarefas)
    objeto_tarefa = Tarefa(novo_id, descricao)
    tarefas.append(objeto_tarefa.to_dict())
    salvar_tarefas(tarefas)
    print(f"Tarefa adicionada com sucesso (ID: {novo_id})")
    
    
    
def listar():
    tarefas = carregar_tarefas()
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return

    for tarefa in tarefas:
        criada_em = datetime.fromisoformat(tarefa['createdAt']).strftime("%d/%m/%Y %H:%M")
        print(f"[{tarefa['id']}] {tarefa['description']} | {tarefa['status']} | criada em {criada_em}")
    
    
def main(): 
        
    if len(sys.argv) == 1:
        print("uso: py task_cli.py <comando> [argumentos]")
        sys.exit(1)
    
    comando = sys.argv[1]
    
    if comando == "add":
        if len(sys.argv) < 3:
            print("uso: py task_cli.py add \"<descrição>\"")
            sys.exit(1)

        descricao = sys.argv[2]
        adicionar(descricao)
        return
    
    if comando == "list":
        listar()
        return
    
    print(f"Erro: comando desconhecido: {comando}")
    sys.exit(1)
            
if __name__ == "__main__":
    main()
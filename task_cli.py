import sys
from armazenamento import carregar_tarefas, salvar_tarefas
from tarefa import Tarefa
from datetime import datetime

STATUS_POSSIVEIS = ["todo", "in-progress", "done"]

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
    
    
    
def listar(status=None):
    tarefas = carregar_tarefas()
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return
    
    tarefas_mostradas = 0

    for tarefa in tarefas:
        if status is None or tarefa["status"] == status:
            tarefas_mostradas += 1
            criada_em = datetime.fromisoformat(tarefa['createdAt']).strftime("%d/%m/%Y %H:%M")
            print(f"[{tarefa['id']}] {tarefa['description']} | {tarefa['status']} | criada em {criada_em}")

    if tarefas_mostradas == 0:
        print(f"Nenhuma tarefa com status \"{status}\".")


def atualizar(id_tarefa, descricao):
    tarefas = carregar_tarefas()
    
    for tarefa in tarefas:
        if tarefa["id"] == id_tarefa:
            agora = datetime.now().isoformat()
            tarefa["description"] = descricao
            tarefa["updatedAt"] = agora
            salvar_tarefas(tarefas)
            return
    
    print(f"Erro: tarefa {id_tarefa} não encontrada.")
    sys.exit(1)
    
    
def remover(id_tarefa):
    tarefas = carregar_tarefas()
    
    for tarefa in tarefas:
        if tarefa["id"] == id_tarefa:
            tarefas.remove(tarefa)
            salvar_tarefas(tarefas)
            return
    
    print(f"Erro: tarefa {id_tarefa} não encontrada.")
    sys.exit(1)
    
    
def mudar_status(id_tarefa, novo_status):
    tarefas = carregar_tarefas()
    
    for tarefa in tarefas:
        if tarefa["id"] == id_tarefa:
            tarefa["status"] = novo_status
            agora = datetime.now().isoformat()
            tarefa["updatedAt"] = agora
            salvar_tarefas(tarefas)
            return
    
    print(f"Erro: tarefa {id_tarefa} não encontrada.")
    sys.exit(1)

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
        if len(sys.argv) >= 3:
            status = sys.argv[2]
            if status not in STATUS_POSSIVEIS:
                print(f"Erro: status inválido: {status}. Use todo, in-progress ou done.")
                sys.exit(1)            

            listar(status)

        else:
            listar()
        return
    
    if comando == "update":
        if len(sys.argv) < 4:
            print("uso: py task_cli.py update <id> \"<descrição>\"")
            sys.exit(1)
        
        try:
            id_tarefa = int(sys.argv[2])
        except ValueError:
            print("Erro: o ID precisa ser um número.")
            sys.exit(1)
        
        descricao = sys.argv[3]
        atualizar(id_tarefa, descricao)
        print(f"Tarefa atualizada com sucesso (ID: {id_tarefa})")
        return
    
    if comando == "delete":
        if len(sys.argv) < 3:
            print("uso: py task_cli.py delete <id>")
            sys.exit(1)
            
        try:
            id_tarefa = int(sys.argv[2])
        except ValueError:
            print("Erro: o ID precisa ser um número.")
            sys.exit(1)
        
        remover(id_tarefa)
        print(f"Tarefa removida com sucesso (ID: {id_tarefa})")
        return
    
    if comando == "mark-in-progress":
        if len(sys.argv) < 3:
            print("uso: py task_cli.py mark-in-progress <id>")
            sys.exit(1)
            
        try:
            id_tarefa = int(sys.argv[2])
        except ValueError:
            print("Erro: o ID precisa ser um número.")
            sys.exit(1)
        
        mudar_status(id_tarefa, "in-progress")
        print(f"Tarefa marcada como in-progress (ID: {id_tarefa})")
        return
    
    if comando == "mark-done":
        if len(sys.argv) < 3:
            print("uso: py task_cli.py mark-done <id>")
            sys.exit(1)
            
        try:
            id_tarefa = int(sys.argv[2])
        except ValueError:
            print("Erro: o ID precisa ser um número.")
            sys.exit(1)
        
        mudar_status(id_tarefa, "done")
        print(f"Tarefa marcada como done (ID: {id_tarefa})")
        return

    print(f"Erro: comando desconhecido: {comando}")
    sys.exit(1)
    
            
if __name__ == "__main__":
    main()
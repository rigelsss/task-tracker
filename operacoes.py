import sys
from datetime import datetime
from armazenamento import carregar_tarefas, salvar_tarefas
from tarefa import Tarefa



def proximo_id(tarefas):
    ids = []
    if not tarefas:
        return 1
    
    for tarefa in tarefas:
        ids.append(tarefa["id"])
    max_id = max(ids)
        
    return max_id + 1


def buscar_tarefa(tarefas: list, id_tarefa: int) -> dict:
    for tarefa in tarefas:
        if tarefa["id"] == id_tarefa:
            return tarefa
        
    print(f"Erro: tarefa {id_tarefa} não encontrada.")
    sys.exit(1)
    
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
        
    tarefa = buscar_tarefa(tarefas, id_tarefa)
    agora = datetime.now().isoformat()
    tarefa["description"] = descricao
    tarefa["updatedAt"] = agora
    salvar_tarefas(tarefas)

    
    
def remover(id_tarefa):
    tarefas = carregar_tarefas()
    
    tarefa = buscar_tarefa(tarefas, id_tarefa)
    tarefas.remove(tarefa)
    salvar_tarefas(tarefas)
    
    
def mudar_status(id_tarefa, novo_status):
    tarefas = carregar_tarefas()
    
    tarefa = buscar_tarefa(tarefas, id_tarefa)
    tarefa["status"] = novo_status
    agora = datetime.now().isoformat()
    tarefa["updatedAt"] = agora
    salvar_tarefas(tarefas)
        
           
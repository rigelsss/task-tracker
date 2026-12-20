import sys
from operacoes import adicionar, listar, atualizar, remover, mudar_status

STATUS_POSSIVEIS = ["todo", "in-progress", "done"]


def converter_id(id_str: str) -> int:
    try:
        return int(id_str)
    except ValueError:
        print("Erro: o ID precisa ser um número.")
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
        novo_id = adicionar(descricao)
        print(f"Tarefa adicionada com sucesso (ID: {novo_id})")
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
        
        id_tarefa = converter_id(sys.argv[2])
        
        descricao = sys.argv[3]
        atualizar(id_tarefa, descricao)
        print(f"Tarefa atualizada com sucesso (ID: {id_tarefa})")
        return
    
    if comando == "delete":
        if len(sys.argv) < 3:
            print("uso: py task_cli.py delete <id>")
            sys.exit(1)
            
        id_tarefa = converter_id(sys.argv[2])
        
        remover(id_tarefa)
        print(f"Tarefa removida com sucesso (ID: {id_tarefa})")
        return
    
    if comando == "mark-in-progress":
        if len(sys.argv) < 3:
            print("uso: py task_cli.py mark-in-progress <id>")
            sys.exit(1)
            
        id_tarefa = converter_id(sys.argv[2])
        
        mudar_status(id_tarefa, "in-progress")
        print(f"Tarefa marcada como in-progress (ID: {id_tarefa})")
        return
    
    if comando == "mark-done":
        if len(sys.argv) < 3:
            print("uso: py task_cli.py mark-done <id>")
            sys.exit(1)
            
        id_tarefa = converter_id(sys.argv[2])
        
        mudar_status(id_tarefa, "done")
        print(f"Tarefa marcada como done (ID: {id_tarefa})")
        return

    print(f"Erro: comando desconhecido: {comando}")
    sys.exit(1)
    
            
if __name__ == "__main__":
    main()
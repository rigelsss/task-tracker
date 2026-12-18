from datetime import datetime


class Tarefa:
    def __init__(self, id, description, status="todo", created_at=None, updated_at=None):
        self.id = id
        self.description = description
        self.status = status 
        
        if created_at is None:
            agora = datetime.now().isoformat()
            self.created_at = agora
            self.updated_at = agora
        else:
            self.created_at = created_at
            self.updated_at = updated_at
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "description": self.description,
            "status": self.status,
            "createdAt": self.created_at,
            "updatedAt": self.updated_at
        }    
        
        
def main():
    # Exemplo de uso da classe Tarefa
    primeira_tarefa = Tarefa(1, "Comprar pão")
    dicionario_tarefa = primeira_tarefa.to_dict()
    segunda_tarefa = Tarefa(dicionario_tarefa["id"], dicionario_tarefa["description"], dicionario_tarefa["status"], dicionario_tarefa["createdAt"], dicionario_tarefa["updatedAt"])
    print(primeira_tarefa.to_dict())
    print(segunda_tarefa.to_dict())
        
if __name__ == "__main__":
    main()
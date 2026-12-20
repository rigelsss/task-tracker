# Task Tracker

Gerenciador de tarefas de linha de comando, feito em Python. Você adiciona, atualiza, apaga e lista tarefas pelo terminal, e marca cada uma como "a fazer", "em andamento" ou "concluída". As tarefas ficam salvas num arquivo JSON, então continuam lá entre uma execução e outra.

## Funcionalidades

- Adicionar, atualizar e apagar tarefas
- Marcar uma tarefa como em andamento ou concluída
- Listar todas as tarefas, ou só as de um status
- Cada tarefa guarda a data e a hora em que foi criada e a da última alteração
- Os dados ficam em `tasks.json`, criado automaticamente na primeira vez que uma tarefa é salva
- Mensagens de erro claras para comandos inexistentes, argumentos faltando, IDs inválidos ou inexistentes, status inválido e arquivo de dados danificado

## Requisitos

- Python 3.12 ou mais recente
- Nenhuma dependência externa: o projeto usa apenas a biblioteca padrão do Python

## Instalação

1. Clone o repositório e entre na pasta:

   ```bash
   git clone https://github.com/rigelsss/task-tracker
   cd task-tracker
   ```

2. Crie e ative um ambiente virtual:

   ```bash
   # Windows (PowerShell)
   py -m venv venv
   venv\Scripts\Activate.ps1

   # Linux / macOS
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Instale as dependências (o arquivo está vazio, mas o passo fica como padrão):

   ```bash
   pip install -r requirements.txt
   ```

## Como usar

Todos os comandos seguem o formato `py task_cli.py <comando> [argumentos]` (no Linux/macOS, `python3` no lugar de `py`).

| Comando | O que faz |
|---|---|
| `add "<descrição>"` | adiciona uma tarefa |
| `update <id> "<nova descrição>"` | muda a descrição de uma tarefa |
| `delete <id>` | apaga uma tarefa |
| `mark-in-progress <id>` | marca a tarefa como em andamento |
| `mark-done <id>` | marca a tarefa como concluída |
| `list` | lista todas as tarefas |
| `list todo` | lista as tarefas a fazer |
| `list in-progress` | lista as tarefas em andamento |
| `list done` | lista as tarefas concluídas |

Exemplo de uso:

```
> py task_cli.py add "Comprar pão"
Tarefa adicionada com sucesso (ID: 1)

> py task_cli.py add "Estudar Python"
Tarefa adicionada com sucesso (ID: 2)

> py task_cli.py mark-in-progress 2
Tarefa marcada como in-progress (ID: 2)

> py task_cli.py list
[1] Comprar pão | todo | criada em 18/12/2026 11:30
[2] Estudar Python | in-progress | criada em 18/12/2026 11:31

> py task_cli.py list done
Nenhuma tarefa com status "done".

> py task_cli.py update 1 "Comprar pão integral"
Tarefa atualizada com sucesso (ID: 1)

> py task_cli.py mark-done 1
Tarefa marcada como done (ID: 1)

> py task_cli.py delete 7
Erro: tarefa 7 não encontrada.
```

## Mensagens de erro

| Situação | Mensagem |
|---|---|
| nenhum comando | `uso: py task_cli.py <comando> [argumentos]` |
| comando inexistente | `Erro: comando desconhecido: <comando>` |
| argumento faltando | o uso do comando, por exemplo `uso: py task_cli.py delete <id>` |
| ID que não é número | `Erro: o ID precisa ser um número.` |
| ID que não existe | `Erro: tarefa 7 não encontrada.` |
| status inválido no `list` | `Erro: status inválido: pendente. Use todo, in-progress ou done.` |
| `tasks.json` que não é JSON válido | `Erro: tasks.json está corrompido.` |
| `tasks.json` com estrutura errada | `Erro: tasks.json está com formato inválido.` |

Em todos esses casos o programa termina com código de saída 1.

## Formato dos dados

O `tasks.json` guarda uma lista de tarefas, e cada tarefa tem estes campos:

| Campo | Descrição |
|---|---|
| `id` | número único da tarefa |
| `description` | descrição curta |
| `status` | `todo`, `in-progress` ou `done` |
| `createdAt` | data e hora de criação (ISO 8601) |
| `updatedAt` | data e hora da última alteração (ISO 8601) |

## Organização do código

| Arquivo | Responsabilidade |
|---|---|
| `task_cli.py` | lê o comando do terminal, valida os argumentos e mostra as mensagens ao usuário |
| `operacoes.py` | as ações sobre as tarefas: adicionar, listar, atualizar, apagar e mudar o status |
| `tarefa.py` | classe `Tarefa`: cria uma tarefa nova e a converte em dicionário para salvar |
| `armazenamento.py` | lê e grava as tarefas no `tasks.json` e confere se o arquivo tem o formato esperado |

## Decisões

- **IDs nunca são reaproveitados.** O próximo ID é sempre o maior existente + 1. Apagar a tarefa 2 não faz uma tarefa nova receber o ID 2.
- **Datas em ISO 8601 no arquivo e em formato brasileiro na tela.** O arquivo usa um formato padrão que qualquer programa entende; a listagem mostra `dd/mm/aaaa hh:mm`.
- **Arquivo danificado interrompe o programa.** Se o `tasks.json` estiver corrompido ou com formato errado, o programa mostra um erro e para, sem gravar nada. Assim o arquivo nunca é sobrescrito e os dados podem ser recuperados à mão.

## Tecnologias

- Python 3.12
- Módulos `json`, `sys` e `datetime` da biblioteca padrão

## Sobre o projeto

Projeto proposto pelo roadmap.sh: https://roadmap.sh/projects/task-tracker

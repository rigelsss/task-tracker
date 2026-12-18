# Task Tracker

Gerenciador de tarefas de linha de comando, feito em Python. Você adiciona, atualiza, apaga e lista tarefas pelo terminal, e marca cada uma como "a fazer", "em andamento" ou "concluída". As tarefas ficam salvas num arquivo JSON, então continuam lá entre uma execução e outra.

## Funcionalidades

- Adicionar, atualizar e apagar tarefas
- Marcar uma tarefa como em andamento ou concluída
- Listar todas as tarefas, ou só as de um status
- Cada tarefa guarda a data e a hora em que foi criada e a da última alteração
- Os dados ficam em `tasks.json`, criado automaticamente na primeira execução
- Mensagens de erro claras para comandos inexistentes, argumentos faltando e IDs que não existem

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
   py -m venv .venv
   .venv\Scripts\Activate.ps1

   # Linux / macOS
   python3 -m venv .venv
   source .venv/bin/activate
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
Tarefa 2 marcada como em andamento.

> py task_cli.py list
[1] Comprar pão | todo | criada em 18/12/2026 11:30
[2] Estudar Python | in-progress | criada em 18/12/2026 11:31

> py task_cli.py list done
Nenhuma tarefa com status "done".

> py task_cli.py delete 7
Erro: tarefa 7 não encontrada.
```

## Formato dos dados

Cada tarefa é guardada em `tasks.json` com estes campos:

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
| `task_cli.py` | lê o comando do terminal e chama a ação certa |
| `tarefa.py` | classe `Tarefa`: os dados de uma tarefa e como ela muda |
| `armazenamento.py` | ler e gravar as tarefas no `tasks.json` |

## Decisões

- **IDs nunca são reaproveitados.** O próximo ID é sempre o maior existente + 1. Apagar a tarefa 2 não faz uma tarefa nova receber o ID 2.
- **Datas em ISO 8601 no arquivo e em formato brasileiro na tela.** O arquivo usa um formato padrão que qualquer programa entende; a listagem mostra `dd/mm/aaaa hh:mm`.

## Tecnologias

- Python 3.12
- Módulos `json`, `sys` e `datetime` da biblioteca padrão

## Sobre o projeto

Projeto proposto pelo roadmap.sh: https://roadmap.sh/projects/task-tracker
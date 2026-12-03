# Projeto Help Desk

Este é um sistema de Help Desk que desenvolvi em Python, com CRUD e integração com banco de dados MySQL. Fiz o projeto para praticar o que venho aprendendo sobre programação, manipulação de dados e desenvolvimento de aplicações.

A ideia é ter um lugar para registrar e gerenciar solicitações de suporte, guardando tudo no banco de dados.

## O que o projeto faz

- Cadastro e gerenciamento de usuários
- Operações de criar, listar, atualizar e excluir registros (CRUD) direto no MySQL
- Validação dos dados que entram no sistema
- Camada de segurança para autenticação
- Rotas separadas por módulo, para manter o código organizado

## Tecnologias

- Python
- MySQL
- As bibliotecas que estão no `requierements.txt`

## Como o projeto está organizado

```
Projeto-Help-Desk/
├── routes/             # rotas da aplicação
├── banco.py            # conexão com o MySQL
├── schemas.py          # modelos e validação de dados
├── security.py         # autenticação e segurança
├── users.py            # lógica dos usuários
└── requierements.txt   # dependências
```

## Como rodar na sua máquina

Você vai precisar do Python 3.10 ou superior, do Git e de um servidor MySQL funcionando.

Primeiro, clone o repositório e entre na pasta:

```bash
git clone https://github.com/kakkauaa/Projeto-Help-Desk.git
cd Projeto-Help-Desk
```

Se quiser, crie um ambiente virtual para não misturar as dependências com as de outros projetos:

```bash
python -m venv venv
source venv/bin/activate      # Linux/macOS
venv\Scripts\activate         # Windows
```

Depois, instale as dependências:

```bash
pip install -r requierements.txt
```

### Banco de dados

Crie o banco no MySQL:

```sql
CREATE DATABASE helpdesk;
```

Em seguida, abra o `banco.py` e coloque os dados da sua conexão (host, usuário, senha e nome do banco). Cuidado para não subir sua senha real para o GitHub.

### Executando

```bash
uvicorn main:app --reload
```

Com o servidor rodando, é só acessar `http://127.0.0.1:8000`.

## O que ainda quero fazer

- Gerenciamento completo de chamados, com status e prioridade
- Atribuir chamados a técnicos
- Histórico e comentários em cada chamado
- Testes automatizados
- Uma interface web para o usuário final

## Contato

Feito por [kakkauaa](https://github.com/kakkauaa). Se tiver sugestão ou encontrar algum problema, fique à vontade para abrir uma [issue](https://github.com/kakkauaa/Projeto-Help-Desk/issues).

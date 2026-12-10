import sqlite3

ARQUIVO = "tarefas.db"


def conectar():
    """Abre a conexão com o banco de dados."""
    conexao = sqlite3.connect(ARQUIVO)
    conexao.row_factory = sqlite3.Row
    return conexao


def criar_tabela():
    """Cria a tabela de tarefas, se ela ainda não existir."""
    conexao = conectar()
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS tarefas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descricao TEXT NOT NULL,
            prioridade TEXT NOT NULL
        )
    """)
    conexao.commit()
    conexao.close()


def inserir_tarefa(descricao, prioridade):
    """Insere uma nova tarefa no banco."""
    conexao = conectar()
    conexao.execute(
        "INSERT INTO tarefas (descricao, prioridade) VALUES (?, ?)",
        (descricao, prioridade),
    )
    conexao.commit()
    conexao.close()


def listar_tarefas():
    """Retorna a lista de todas as tarefas cadastradas."""
    conexao = conectar()
    cursor = conexao.execute("SELECT id, descricao, prioridade FROM tarefas")
    tarefas = cursor.fetchall()
    conexao.close()
    return tarefas


def excluir_tarefa(id_tarefa):
    """Exclui a tarefa com o id informado."""
    conexao = conectar()
    conexao.execute("DELETE FROM tarefas WHERE id = ?", (id_tarefa,))
    conexao.commit()
    conexao.close()
import sqlite3

def conectar():
    """Abre o banco compras.db."""
    conexao = sqlite3.connect("compras.db")
    conexao.row_factory = sqlite3.Row
    return conexao

def criar_tabela():
    """Cria a tabela compras, se ainda não existir."""
    conexao = conectar()
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS compras (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item TEXT,
            categoria TEXT
        )
    """)
    conexao.commit()
    conexao.close()

def inserir_item(item, categoria):
    """Salva um item no banco."""
    conexao = conectar()
    conexao.execute(
        "INSERT INTO compras (item, categoria) VALUES (?, ?)",
        (item, categoria)
    )
    conexao.commit()
    conexao.close()

def listar_itens():
    """Devolve todos os itens, do mais antigo para o mais novo."""
    conexao = conectar()
    itens = conexao.execute("SELECT * FROM compras ORDER BY id").fetchall()
    conexao.close()
    return itens

def excluir_item(id_compra):
    """Apaga o item com o id informado."""
    conexao = conectar()
    conexao.execute("DELETE FROM compras WHERE id = ?", (id_compra,))
    conexao.commit()
    conexao.close()
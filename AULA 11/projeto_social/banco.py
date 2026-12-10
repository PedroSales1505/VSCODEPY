import sqlite3

def conectar():
    """Abre o banco chat.db."""
    conexao = sqlite3.connect("chat.db")
    conexao.row_factory = sqlite3.Row
    return conexao

def criar_tabela():
    """Cria a tabela mensagens, se ainda não existir."""
    conexao = conectar()
    conexao.execute("CREATE TABLE IF NOT EXISTS mensagens (id INTEGER PRIMARY KEY AUTOINCREMENT, autor TEXT, texto TEXT, data_hora TEXT)")
    conexao.commit()
    conexao.close()

def inserir_mensagem(autor, texto, data_hora):
    """Salva uma mensagem no banco."""
    conexao = conectar()
    conexao.execute("INSERT INTO mensagens (autor, texto, data_hora) VALUES (?, ?, ?)", (autor, texto, data_hora))
    conexao.commit()
    conexao.close()

def listar_mensagens():
    """Devolve todas as mensagens, da mais antiga para a mais nova."""
    conexao = conectar()
    mensagens = conexao.execute("SELECT * FROM mensagens ORDER BY id").fetchall()
    conexao.close()
    return mensagens

def excluir_mensagem(id_mensagem):
    """Apaga a mensagem com o id informado."""
    conexao = conectar()
    conexao.execute("DELETE FROM mensagens WHERE id = ?", (id_mensagem,))
    conexao.commit()
    conexao.close()
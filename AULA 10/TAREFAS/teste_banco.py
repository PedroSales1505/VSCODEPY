import sqlite3
# Conectar e criar a tabela
# 
conexao = sqlite3.connect('tarefas.db')

conexao.execute(""" 
    CREATE TABLE IF NOT EXISTS tarefas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    descricao TEXT NOT NULL,
    prioridade TEXT NOT NULL
    )
    """)

conexao.execute(
    "INSERT INTO tarefas (descricao, prioridade) VALUES (?, ?)",
    ('Estudar Python', 'Alta')
)
conexao.execute(
    'INSERT INTO tarefas (descricao, prioridade) VALUES (?, ?)',
    ('Comprar caderno', 'Baixa'),
)
conexao.commit()

# Excluir
conexao.execute('DELETE FROM tarefas WHERE id = ?', (1,))
conexao.commit()

# Consultar
cursor = conexao.execute('SELECT id, descricao, prioridade FROM tarefas')
for linha in cursor.fetchall():
    print(linha)

conexao.close()
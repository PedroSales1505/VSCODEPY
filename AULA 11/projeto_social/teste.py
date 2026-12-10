import banco

banco.criar_tabela()
banco.inserir_mensagem("Ana", "Oi, pessoal!", "10/12 13:45")

for mensagem in banco.listar_mensagens():
    print(
        mensagem["id"],
        mensagem["autor"],
        mensagem["texto"],
        mensagem["data_hora"],
    )
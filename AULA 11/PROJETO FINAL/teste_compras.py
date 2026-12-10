import banco_compras

banco_compras.criar_tabela()

banco_compras.inserir_item("Arroz", "Mercado")
banco_compras.inserir_item("Dipirona", "Farmácia")
banco_compras.inserir_item("Caderno", "Papelaria")

print("--- Lista inicial ---")
for linha in banco_compras.listar_itens():
    print(f"{linha['id']} - {linha['item']} - {linha['categoria']}")

banco_compras.excluir_item(2)

print("\n--- Lista após excluir o id 2 ---")
for linha in banco_compras.listar_itens():
    print(f"{linha['id']} - {linha['item']} - {linha['categoria']}")
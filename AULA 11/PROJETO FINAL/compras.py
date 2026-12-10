import flet as ft
import banco_compras

banco_compras.criar_tabela()


def cor_da_categoria(categoria):
    if categoria == "Mercado":
        return ft.Colors.GREEN
    elif categoria == "Farmácia":
        return ft.Colors.RED
    elif categoria == "Papelaria":
        return ft.Colors.BLUE_700
    elif categoria == "Padaria":
        return ft.Colors.ORANGE_700
    elif categoria == "Limpeza":
        return ft.Colors.PURPLE_700
    else:
        return ft.Colors.GREY_800


def main(page: ft.Page):
    """Monta e controla a interface da lista de compras."""
    page.title = "Lista de compras"
    page.window.width = 450
    page.window.height = 650
    page.bgcolor = ft.Colors.BLUE_GREY_50

    titulo = ft.Text(
        "Minha Lista de Compras",
        size=24,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.BLUE_900,
    )

    campo_item = ft.TextField(
        label="Item",
        expand=True,
        bgcolor=ft.Colors.WHITE,
    )
    campo_categoria = ft.Dropdown(
        label="Categoria",
        width=160,
        bgcolor=ft.Colors.WHITE,
        options=[
            ft.DropdownOption("Mercado"),
            ft.DropdownOption("Farmácia"),
            ft.DropdownOption("Papelaria"),
            ft.DropdownOption("Padaria"),
            ft.DropdownOption("Limpeza"),
        ],
    )
    lista = ft.ListView(expand=True, spacing=5)
    contador = ft.Text("Itens: 0", weight=ft.FontWeight.W_600)

    def atualizar_contador():
        """Mostra a quantidade de itens da lista."""
        contador.value = "Itens: " + str(len(lista.controls))

    def criar_linha(id_item, texto, categoria):
        """Cria a linha de um item com o botão de excluir."""
        linha = ft.Row()

        def excluir(e):
            """Remove este item do banco e atualiza a tela."""
            banco_compras.excluir_item(id_item)
            carregar_lista()
            page.update()

        linha.controls = [
            ft.Text(
                texto,
                expand=True,
                color=cor_da_categoria(categoria),
                weight=ft.FontWeight.W_500,
            ),
            ft.IconButton(
                icon=ft.Icons.DELETE,
                icon_color=ft.Colors.RED_400,
                on_click=excluir,
            ),
        ]
        return linha

    def carregar_lista():
        """Limpa a lista da tela e mostra os itens salvos no banco."""
        lista.controls.clear()
        itens = banco_compras.listar_itens()
        for item in itens:
            texto = f"{item['item']} - {item['categoria']}"
            lista.controls.append(
                criar_linha(item["id"], texto, item["categoria"])
            )
        atualizar_contador()

    def adicionar(e):
        """Valida e salva o item no banco de dados."""
        nome_item = campo_item.value.strip()
        if nome_item == "" or campo_categoria.value is None:
            page.show_dialog(
                ft.SnackBar(ft.Text("Preencha o item e a categoria."))
            )
            return

        banco_compras.inserir_item(nome_item, campo_categoria.value)
        campo_item.value = ""
        carregar_lista()
        page.update()

    page.add(
        titulo,
        ft.Row([campo_item, campo_categoria]),
        ft.Button(
            "Adicionar",
            on_click=adicionar,
            bgcolor=ft.Colors.BLUE_700,
            color=ft.Colors.WHITE,
        ),
        contador,
        lista,
    )

    carregar_lista()
    page.update()


ft.run(main)
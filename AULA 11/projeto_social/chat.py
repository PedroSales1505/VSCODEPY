import flet as ft
import banco


def main(page: ft.Page):
    page.title = "Chat da Turma"
    page.window.width = 500
    page.window.height = 750

    banco.criar_tabela()

    campo_nome = ft.TextField(label="Seu nome", width=200)
    campo_mensagem = ft.TextField(label="Digite sua mensagem", expand=True)
    lista = ft.ListView(expand=True, spacing=8, auto_scroll=True)

    def enviar(e):
        """Confere os campos e grava a mensagem no banco."""
        page.show_dialog(ft.SnackBar(ft.Text("Em construção")))

    def atualizar(e):
        """Recarrega a conversa."""
        page.show_dialog(ft.SnackBar(ft.Text("Em construção")))

    page.add(
        ft.Row([
            ft.Text("Chat da Turma", size=26, weight=ft.FontWeight.BOLD, expand=True),
            ft.IconButton(icon=ft.Icons.REFRESH, on_click=atualizar),
        ]),
        campo_nome,
        ft.Divider(),
        lista,
        ft.Row([
            campo_mensagem,
            ft.IconButton(icon=ft.Icons.SEND, icon_color=ft.Colors.BLUE, on_click=enviar),
        ]),
    )


ft.run(main)
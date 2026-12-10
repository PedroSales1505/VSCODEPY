from datetime import datetime

import flet as ft
import banco

def main(page: ft.Page):
    page.title = "Chat da Turma"
    page.window.width = 500
    page.window.height = 750

    banco.criar_tabela()

    campo_nome = ft.TextField(label="Seu nome", width=200, color=ft.Colors.WHITE)
    campo_mensagem = ft.TextField(label="Digite sua mensagem", expand=True, color=ft.Colors.WHITE)
    lista = ft.ListView(expand=True, spacing=8, auto_scroll=True)

    def mostrar_mensagem(texto):
        """Mostra um aviso na parte de baixo da janela."""
        page.show_dialog(ft.SnackBar(ft.Text(texto, color=ft.Colors.BLACK)))

    def criar_balao(mensagem):
        """Cria o balão de uma mensagem. As suas ficam azuis e têm lixeira."""
        id_mensagem = mensagem["id"]

        def excluir(e):
            banco.excluir_mensagem(id_mensagem)
            avisar_todos()

        if mensagem["autor"] == campo_nome.value.strip():
            cor = ft.Colors.BLUE_100
            lixeira = ft.IconButton(icon=ft.Icons.DELETE, icon_size=18, on_click=excluir)
        else:
            cor = ft.Colors.GREY_200
            lixeira = ft.Container()

        balao = ft.Container(
            content=ft.Column([
                ft.Text(
                    mensagem["autor"] + "  " + mensagem["data_hora"],
                    size=12,
                    weight=ft.FontWeight.BOLD,
                    color=ft.Colors.BLACK,
                ),
                ft.Text(
                    mensagem["texto"],
                    size=15,
                    color=ft.Colors.BLACK,
                ),
            ], spacing=2),
            bgcolor=cor,
            padding=10,
            border_radius=10,
            expand=True,
        )
        return ft.Row([balao, lixeira])

    def carregar_lista():
        """Busca as mensagens no banco e monta a conversa na tela."""
        lista.controls.clear()
        for mensagem in banco.listar_mensagens():
            lista.controls.append(criar_balao(mensagem))
        page.update()

    def avisar_todos():
        """Avisa todas as janelas abertas para recarregar a conversa."""
        page.pubsub.send_all("atualizar")

    def ao_receber_aviso(aviso):
        """Recarrega a conversa quando chega um aviso de outra janela."""
        carregar_lista()

    page.pubsub.subscribe(ao_receber_aviso)

    def enviar(e):
        """Valida os campos e grava a mensagem no banco."""
        nome = campo_nome.value.strip()
        texto = campo_mensagem.value.strip()
        if nome == "":
            mostrar_mensagem("Digite o seu nome antes de enviar.")
            return
        if texto == "":
            mostrar_mensagem("A mensagem está vazia.")
            return

        data_hora = datetime.now().strftime("%d/%m %H:%M")
        banco.inserir_mensagem(nome, texto, data_hora)
        campo_mensagem.value = ""
        avisar_todos()

    def atualizar(e):
        """Recarrega a conversa pelo botão."""
        carregar_lista()

    campo_mensagem.on_submit = enviar

    page.add(
        ft.Row([
            ft.Text("Chat da Turma", size=26, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE, expand=True),
            ft.IconButton(icon=ft.Icons.REFRESH, tooltip="Atualizar", on_click=atualizar),
        ]),
        campo_nome,
        ft.Divider(),
        lista,
        ft.Row([
            campo_mensagem,
            ft.IconButton(icon=ft.Icons.SEND, icon_color=ft.Colors.WHITE, on_click=enviar),
        ]),
    )
    carregar_lista()

ft.run(main, view=ft.AppView.WEB_BROWSER, port=8550)
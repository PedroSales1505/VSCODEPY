import flet as ft
import banco


def main(page: ft.Page):
    page.title = "Lista de tarefas"
    page.window.width = 400
    page.window.height = 700

    banco.criar_tabela()

    titulo = ft.Text("Minhas tarefas", size=26, weight=ft.FontWeight.BOLD)
    campo_tarefa = ft.TextField(label="Nova tarefa", expand=True)
    campo_prioridade = ft.Dropdown(
        label="Prioridade",
        width=150,
        options=[
            ft.DropdownOption("Alta"),
            ft.DropdownOption("Média"),
            ft.DropdownOption("Baixa"),
        ],
    )
    contador = ft.Text("Tarefas: 0")
    lista = ft.ListView(expand=True, spacing=5)

    def mostrar_aviso(mensagem):
        snackbar = ft.SnackBar(content=ft.Text(mensagem), open=True)
        page.overlay.append(snackbar)
        page.update()

    def criar_item(id_tarefa, descricao, prioridade):
        """Cria a linha de uma tarefa com o botão de excluir."""

        def excluir(e):
            """Exclui esta tarefa do banco e recarrega a lista."""
            banco.excluir_tarefa(id_tarefa)
            carregar_lista()

        return ft.Row([
            ft.Checkbox(label=f"{descricao} ({prioridade})", expand=True),
            ft.IconButton(
                icon=ft.Icons.DELETE,
                icon_color=ft.Colors.RED,
                on_click=excluir,
            ),
        ])

    def carregar_lista():
        """Busca as tarefas no banco e mostra na tela."""
        lista.controls.clear()
        for tarefa in banco.listar_tarefas():
            item = criar_item(tarefa["id"], tarefa["descricao"], tarefa["prioridade"])
            lista.controls.append(item)
        contador.value = f"Tarefas: {len(lista.controls)}"
        page.update()

    def adicionar(e):
        """Valida os campos, salva a tarefa no banco e recarrega a lista."""
        descricao = (campo_tarefa.value or "").strip()
        if not descricao or campo_prioridade.value is None:
            mostrar_aviso("Preencha a tarefa e a prioridade.")
            return

        banco.inserir_tarefa(descricao, campo_prioridade.value)
        campo_tarefa.value = ""
        carregar_lista()

    page.add(
        titulo,
        ft.Row([campo_tarefa, campo_prioridade]),
        ft.Button("Adicionar", on_click=adicionar),
        contador,
        lista,
    )

    carregar_lista()


ft.run(main)
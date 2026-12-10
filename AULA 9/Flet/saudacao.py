import flet as ft

def main(page: ft.Page):
    page.title = 'Saudação'
    page.window.width = 400
    page.window.height = 700
    
    
    campoNome = ft.TextField(label='Digite seu nome: ')
    mensagem = ft.Text(size = 30)
    
    def saudar(e):
        """Mostrar uma saudação com o nome digitado"""
        if (campoNome.value == ''):
            mensagem.value = 'Digite seu nome antes de clicar'
        else:
            mensagem.value = 'Olá, ' + campoNome.value
            campoNome.value = ''
            
    page.update()
    botao = ft.Button('Saudar', on_click = saudar)
        
    page.add(campoNome, botao, mensagem)


ft.run(main)
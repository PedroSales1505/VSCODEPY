import flet as ft


def main(page: ft.Page):
    page.title = 'Meu primeiro app!'
    page.window.width = 400
    page.window.height = 700
    
    titulo = ft.Text('Bem vindo!', size = 30, weight=ft.FontWeight.BOLD, color = ft.Colors.PURPLE)
    subtitulo = ft.Text('Este é meu primeiro app', size = 16, color = ft.Colors.GREEN)
    aviso = ft.Text('Feito com Python e Flet', color = ft.Colors.YELLOW)
    
    
    
    page.add(titulo, subtitulo, aviso)
 

    
ft.run(main)
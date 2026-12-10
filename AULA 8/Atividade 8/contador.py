import flet as ft


def main(page: ft.Page):
    
    page.title = 'Contador'
    page.window.width = 400
    page.window.height = 700
    
    num = 0
    numero = ft.Text(str(num), size = 50)
    
    def adicao(e):
        nonlocal num
        num += 1
        numero.value = str(num)
        page.update()
            
            
    def subtrair(e):
        nonlocal num
        num -= 1
        numero.value = str(num)
        page.update()

    def zerar(e):
        nonlocal num
        num = 0
        numero.value = str(0)
        page.update()
        
    botaoAdd = ft.Button('+1', on_click = adicao)
    botaoRem = ft.Button('-1', on_click = subtrair)
    botaoZer = ft.Button('Zerar', on_click = zerar)
    
    page.add(
        numero,
        botaoAdd,
        botaoRem,
        botaoZer
    )
    
ft.run(main)
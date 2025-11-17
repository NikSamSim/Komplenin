import flet as ft
from theme import *
from views.beranda_view import BerandaView

def main(page: ft.Page):
    page.title = "Komplenin"

    page.fonts = {
        "Poppins": "assets/fonts/Poppins-Regular.ttf",
        "Poppins-Medium": "assets/fonts/Poppins-Medium.ttf",
        "Poppins-SemiBold": "assets/fonts/Poppins-SemiBold.ttf",
        "Poppins-Bold": "assets/fonts/Poppins-Bold.ttf",
    }

    # SET DEFAULT FONT FOR ALL TEXT
    page.theme = ft.Theme(font_family="Poppins")

    page.bgcolor = BASE["white"]
    page.padding = PADDING["md"];   
    
    page.add(
        
        ft.Row(
            expand=True,
            controls=[
                ft.Container(expand=True, content=BerandaView(page))
            ]
        )
    )

ft.app(target=main)

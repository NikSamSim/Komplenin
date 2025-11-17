import flet as ft
from theme import *
from views.components.sidebar import Sidebar
from views.beranda_view import BerandaView

def main(page: ft.Page):
    page.title = "Komplenin"
    page.bgcolor = BASE["white"]
    page.padding = PADDING["md"];   

    page.add(
        ft.Row(
            expand=True,
            controls=[
                Sidebar(selected="beranda"),
                ft.Container(expand=True, content=BerandaView(page))
            ]
        )
    )

ft.app(target=main)

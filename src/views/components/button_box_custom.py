import flet as ft
from theme import *

class ButtonBox(ft.Container):

    def __init__(
        self,
        text="",
        width=180,
        radius=RADIUS["md"],
        on_click=None,
        bgcolor=SECONDARY[500],
        text_color="white",
        border_color=None,
        icon_left=None,
        icon_right=None,
    ):
        super().__init__()

        self.width = width
        self.padding = ft.padding.symmetric(vertical=10, horizontal=20)
        self.border_radius = radius

        # COLORS
        self.bgcolor = bgcolor
        self.text_color = text_color
        self.border = ft.border.all(1, border_color) if border_color else None

        # CONTENT
        controls = []

        if icon_left:
            controls.append(ft.Icon(icon_left, size=18, color=text_color))

        controls.append(
            ft.Text(text, size=16, weight=ft.FontWeight.W_500, color=text_color)
        )

        if icon_right:
            controls.append(ft.Icon(icon_right, size=18, color=text_color))

        self.content = ft.Row(
            controls=controls,
            spacing=8,
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )

        # CLICK EVENT
        self.on_click = on_click

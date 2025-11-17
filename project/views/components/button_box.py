import flet as ft
from theme import NEUTRALS, SECONDARY, PRIMARY, RADIUS, SHADOWS

class TextButton(ft.Container):

    def __init__(self, text, width=None, disabled=False, on_click=None):
        super().__init__()

        self.disabled = disabled

        self.text_control = ft.Text(
            text,
            color=NEUTRALS[400] if disabled else "white"
        )

        self.padding = ft.padding.symmetric(vertical=10, horizontal=20)
        self.border_radius = RADIUS["lg"]
        self.bgcolor = NEUTRALS[200] if disabled else PRIMARY[500]
        self.shadow = None
        self.width = width

        self.content = self.text_control

        # Hover
        self.on_hover = self.handle_hover

        # Click
        if on_click and not disabled:
            self.on_click = lambda e: on_click()

    def handle_hover(self, e):
        if self.disabled:
            return

        if e.data == "true":   # HOVER
            self.bgcolor = PRIMARY[400]
            self.shadow = SHADOWS["elevation_1"]
        else:
            self.bgcolor = PRIMARY[500]
            self.shadow = None

        self.update()

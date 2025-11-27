import flet as ft
from theme import NEUTRALS, PRIMARY, SECONDARY, RADIUS, SHADOWS


class ButtonBox(ft.Container):

    def __init__(
        self,
        text="",
        width=None,
        radius=None,
        disabled=False,
        on_click=None,
        icon_left=None,
        icon_right=None,
    ):
        super().__init__()

        self.disabled = disabled
        self.text = text
        self.icon_left = icon_left
        self.icon_right = icon_right

        # BASE STYLE
        self.padding = ft.padding.symmetric(vertical=10, horizontal=20)
        self.border_radius = radius
        self.shadow = None
        self.width = width

        # Colors based on state
        if disabled:
            self.bgcolor = NEUTRALS[200]
            self.icon_text_color = NEUTRALS[500]
        else:
            self.bgcolor = SECONDARY[500]    # ENABLE default
            self.icon_text_color = "white"

        # TEXT CONTROL
        text_control = ft.Text(
            text,
            color=self.icon_text_color,
            weight=ft.FontWeight.W_500,
            size=16
        )

        # ICONS 
        controls = []

        # ICON LEFT
        if icon_left:
            controls.append(
                ft.Icon(
                    icon_left,
                    size=18,
                    color=self.icon_text_color,
                )
            )

        # TEXT
        controls.append(text_control)

        # ICON RIGHT
        if icon_right:
            controls.append(
                ft.Icon(
                    icon_right,
                    size=18,
                    color=self.icon_text_color,
                )
            )

        # LAYOUT 
        self.content = ft.Row(
            controls=controls,
            spacing=8,
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )

        # Hover only when enabled
        if not disabled:
            self.on_hover = self.handle_hover
            self.on_click = self.handle_active(on_click) if on_click else None


    # ACTIVE / CLICK 
    def handle_active(self, callback):
        def inner(e):
            self.bgcolor = PRIMARY[500]
            self.shadow = SHADOWS["elevation_2"]
            self.update()

            if callback:
                callback()

        return inner

    # HOVER 
    def handle_hover(self, e):

        if e.data == "true":     
            self.bgcolor = PRIMARY[500]
            self.icon_text_color = "white"
            self.shadow = SHADOWS["elevation_1"]
        else:                     
            self.bgcolor = SECONDARY[500]
            self.icon_text_color = "white"
            self.shadow = None

        for ctrl in self.content.controls:
            if isinstance(ctrl, ft.Text):
                ctrl.color = self.icon_text_color
            if isinstance(ctrl, ft.Icon):
                ctrl.color = self.icon_text_color

        self.update()

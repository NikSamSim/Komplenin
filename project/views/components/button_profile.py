import flet as ft
from theme import NEUTRALS, SECONDARY, SHADOWS


class ProfileButton(ft.Container):

    def __init__(self, image_src=None, disabled=False, active=False, on_click=None):
        super().__init__()

        self.disabled = disabled
        self.active = active
        self.on_click_callback = on_click

        self.size = 44
        self.scale = 1.00

        # CONTENT: foto atau fallback icon
        if image_src:
            content = ft.Image(
                src=image_src,
                width=34,
                height=34,
                border_radius=9999,
                fit=ft.ImageFit.COVER,
            )
        else:
            content = ft.Icon(
                ft.Icons.ACCOUNT_CIRCLE,
                size=30,
                color=self._icon_color(),
            )

        self.inner = ft.Container(
            content=content,
            alignment=ft.alignment.center,
            expand=True,
        )

        # BASE BUTTON STYLE

        self.width = self.size
        self.height = self.size
        self.border_radius = 9999
        self.padding = 0
        self.bgcolor = self._bg_color()

        self.content = self.inner

        self.animate = 150
        self.animate_scale = 150

        # EVENTS
        self.on_hover = self._hover
        self.on_click = self._click if on_click and not disabled else None


    # ICON STYLE
    def _icon_color(self):
        if self.disabled:
            return NEUTRALS[300]
        if self.active:
            return SECONDARY[900]
        return NEUTRALS[500]


    # BACKGROUND STYLE
    def _bg_color(self):
        if self.active:
            return NEUTRALS[200]    
        return None                


    # HOVER
    def _hover(self, e):
        if self.disabled:
            return

        is_hover = e.data == "true"

        if self.active:
            self.scale = 1.08 if is_hover else 1.00

        else:
            self.bgcolor = (
                ft.Colors.with_opacity(1, NEUTRALS[200])
                if is_hover else None
            )
            self.scale = 1.08 if is_hover else 1.00

        self.update()


    # CLICK
    def _click(self, e):
        if self.on_click_callback:
            self.on_click_callback()

        self.active = not self.active

        if isinstance(self.inner.content, ft.Icon):
            self.inner.content.color = self._icon_color()

        self.bgcolor = self._bg_color()

        self.shadow = SHADOWS["elevation_2"] if self.active else SHADOWS["elevation_1"]

        self.scale = 1.00
        self.update()

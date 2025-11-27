import flet as ft
from theme import NEUTRALS, SECONDARY


class IconButton(ft.Container):

    def __init__(self, icon, size=22, disabled=False, active=False, on_click=None):
        super().__init__()

        self.disabled = disabled
        self.active = active
        self.on_click_callback = on_click

        self.button_size = 40
        self.scale = 1.00

        self.icon = ft.Icon(
            icon,
            size=size,
            color=self._icon_color()
        )

        self.inner = ft.Container(
            content=self.icon,
            alignment=ft.alignment.center,
            expand=True
        )

        self.width = self.button_size
        self.height = self.button_size
        self.border_radius = 9999
        self.padding = 0
        self.bgcolor = self._bg_color()
        self._base_bgcolor = self.bgcolor
        self.content = self.inner

        self.animate = 150
        self.animate_scale = 150

        self.on_hover = self._hover
        self.on_click = self._click if (on_click and not disabled) else None

    def _icon_color(self):
        if self.disabled:
            return NEUTRALS[300]      
        if self.active:
            return NEUTRALS[900]      
        return NEUTRALS[400]          

    def _bg_color(self):
        if self.disabled:
            return None
        return None
    
    def current_color(self):
        return self._icon_color()


    def _hover(self, e):
        if self.disabled:
            return

        is_hover = e.data == "true"

        if self.active:
            self.scale = 1.08 if is_hover else 1.00
            self.icon.color = SECONDARY[900]
            self.bgcolor = getattr(self, "_base_bgcolor", None)
        else:
            if is_hover:
                self.icon.color = SECONDARY[900]    
                self.scale = 1.08
            else:
                self.icon.color = NEUTRALS[400]      
                self.scale = 1.00
            
            self.bgcolor = None

        self.update()


    def _click(self, e):
        if self.disabled:
            return

        prev_active = self.active

        self.active = not self.active
        self.icon.color = self._icon_color()
        self.bgcolor = self._bg_color()
        self.scale = 1.00
        self.update()

        if self.on_click_callback:
            try:
                try:
                    self.on_click_callback(e)
                except TypeError:
                    self.on_click_callback()
            except Exception:
                self.active = prev_active
                self.icon.color = self._icon_color()
                self.bgcolor = self._bg_color()
                self.scale = 1.00
                self.update()

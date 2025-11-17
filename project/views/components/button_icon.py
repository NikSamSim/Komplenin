import flet as ft
from theme import NEUTRALS, SECONDARY


class IconButton(ft.Container):

    def __init__(self, icon, size=20, disabled=False, active=False, on_click=None):
        super().__init__()

        self.disabled = disabled
        self.active = active
        self.on_click_callback = on_click

        self.size_base = 40
        self.scale = 1.00

        # ICON WRAPPER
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

        # BASE BUTTON STYLE
        self.width = self.size_base
        self.height = self.size_base
        self.border_radius = 9999
        self.padding = 0
        self.bgcolor = self._bg_color()
        self.content = self.inner

        # ANIMATIONS
        self.animate = 150
        self.animate_scale = 150

        # BEHAVIOURS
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

        if is_hover:
            self.icon.color = SECONDARY[900]
            self.bgcolor = NEUTRALS[200] 
            self.scale = 1.08   
        else:
            self.icon.color = NEUTRALS[500]
            self.bgcolor = None
            self.scale = 1.00

        self.update()


    # CLICK  
    def _click(self, e):
        if self.on_click_callback:
            self.on_click_callback()

        # Toggle state
        self.active = not self.active

        # Update style
        self.icon.color = self._icon_color()
        self.bgcolor = self._bg_color()
        self.scale = 1.00

        self.update()

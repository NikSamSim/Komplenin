import flet as ft
from theme import NEUTRALS, SECONDARY


class IconButton(ft.Container):

    def __init__(self, icon, size=22, disabled=False, active=False, on_click=None):
        super().__init__()

        self.disabled = disabled
        self.active = active
        self.on_click_callback = on_click

        # BASE SIZE
        self.button_size = 40
        self.scale = 1.00

        # ICON CONTROL
        self.icon = ft.Icon(
            icon,
            size=size,
            color=self._icon_color()
        )

        # INNER WRAPPER
        self.inner = ft.Container(
            content=self.icon,
            alignment=ft.alignment.center,
            expand=True
        )

        # BASE STYLE
        self.width = self.button_size
        self.height = self.button_size
        self.border_radius = 9999
        self.padding = 0
        # initialize base bgcolor and keep as reference for hover state
        self.bgcolor = self._bg_color()
        self._base_bgcolor = self.bgcolor
        self.content = self.inner

        # ANIMATIONS
        self.animate = 150
        self.animate_scale = 150

        # BEHAVIOUR
        self.on_hover = self._hover
        self.on_click = self._click if (on_click and not disabled) else None


    # COLOR
    def _icon_color(self):
        if self.disabled:
            return NEUTRALS[300]      
        if self.active:
            return NEUTRALS[900]      
        return NEUTRALS[400]          

    def _bg_color(self):
        # return a sensible default background depending on state
        if self.disabled:
            return None
        # default: transparent
        return None
    
    def current_color(self):
        return self._icon_color()


    # HOVER
    def _hover(self, e):
        if self.disabled:
            return

        is_hover = e.data == "true"

        if self.active:
            self.scale = 1.08 if is_hover else 1.00
            self.icon.color = SECONDARY[900]
            # restore to base bgcolor when active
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


    #CLICK
    def _click(self, e):
        if self.disabled:
            return

        prev_active = self.active

        # Optimistically toggle
        self.active = not self.active
        self.icon.color = self._icon_color()
        self.bgcolor = self._bg_color()
        self.scale = 1.00
        self.update()

        if self.on_click_callback:
            try:
                # Try calling with event first (for callbacks that need it), fallback to without event
                try:
                    self.on_click_callback(e)
                except TypeError:
                    self.on_click_callback()
            except Exception:
                # Backend/frontend callback failed – revert visual state
                self.active = prev_active
                self.icon.color = self._icon_color()
                self.bgcolor = self._bg_color()
                self.scale = 1.00
                self.update()

import flet as ft
from theme import *
from views.components.button_icon import IconButton


class ReactionItem(ft.Row):
    def __init__(
        self,
        icon,
        enable=False,
        count=0,
        active=False,
        on_click=None,
    ):
        super().__init__()

        # === Icon Button ===
        self.button = IconButton(
            icon=icon,
            size=20,
            active=active,
            disabled=not enable,
            on_click=self._handle_click(on_click)
        )

        # === Count Text ===
        self.count_text = ft.Text(
            str(count),
            style=TEXT_STYLE["btn_md"],
            color=self._resolve_color(active),
        )

        # === Layout ===
        self.spacing = 6
        self.controls = [self.button, self.count_text]


    # -----------------------------
    # INTERNAL HELPERS
    # -----------------------------
    def _resolve_color(self, state):
        if state:
            return SECONDARY[900]
        return NEUTRALS[500]

    def update_count(self, new_count: int):
        """Update the count display without recreating the component"""
        self.count_text.value = str(new_count)
        self.count_text.update()
    
    def update_active(self, active: bool):
        """Update the active state without recreating the component"""
        self.button.active = active
        self.button.update()
        self.count_text.color = self._resolve_color(active)
        self.count_text.update()

    def _handle_click(self, callback):
        def inner(e):
            # Toggle active state
            try:
                self.button.active = not self.button.active
                self.button.update()
            except Exception:
                pass

            # Update color
            try:
                self.count_text.color = self._resolve_color(self.button.active)
                self.count_text.update()
            except Exception:
                pass

            # Run callback if any
            if callback:
                try:
                    callback()
                except Exception:
                    pass

        return inner

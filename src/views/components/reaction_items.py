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
    ):
        super().__init__()

        # === Icon Button ===
        self.button = IconButton(
            icon=icon,
            size=20,
            active=active,
            disabled=not enable,
            on_click=self._handle_click(active)
        )

        # === Count Text ===
        self.count_text = ft.Text(
            str(count),
            style=TEXT_STYLE["btn_md"],
            color=self._resolve_color(enable),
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


    def _handle_click(self, callback):
        def inner(e):
            # Toggle active state
            self.button.active = not self.button.active
            self.button.update()

            # Update color
            self.count_text.color = self._resolve_color(self.button.active)
            self.count_text.update()

            # Run callback if any
            if callback:
                callback()

        return inner

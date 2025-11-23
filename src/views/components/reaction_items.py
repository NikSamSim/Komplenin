import flet as ft
from theme import *
from views.components.button_icon import IconButton


class ReactionItem(ft.Row):
    def __init__(
        self,
        icon,
        state=False,
        count=0,
        on_click=None,
    ):
        super().__init__()

        # === Icon Button ===
        self.button = IconButton(
            icon=icon,
            size=20,
            active=state,
            disabled=False,
            on_click=self._handle_click(on_click)
        )

        # === Count Text ===
        self.count_text = ft.Text(
            str(count),
            style=TEXT_STYLE["btn_md"],
            color=self._resolve_color(state),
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
                try:
                    callback()
                except Exception:
                    pass

        return inner

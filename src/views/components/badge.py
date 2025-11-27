import flet as ft
from theme import *


class Badge(ft.Container):
    def __init__(self, text="Status Laporan"):
        super().__init__()

        self.width = 280
        self.height = 36
        self.bgcolor = NEUTRALS[200]
        self.border_radius = 50
        self.alignment = ft.alignment.center
        self.tooltip = text
        
        self.padding = ft.padding.symmetric(
            vertical=8, 
            horizontal=16
        )

        # Konten
        self.content = ft.Text(
            text.capitalize(),
            size=16,
            color=NEUTRALS[700],
            weight=FONT_WEIGHT["medium"],
            max_lines=1,
            overflow="ellipsis",
        )

        # Non-interactive
        self.on_click = None
        self.disabled = True

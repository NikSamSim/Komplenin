import flet as ft
from theme import SPACING, NEUTRALS
from views.components.search_bar import SearchBar
from views.components.button_profile import ButtonProfile

# HEADER UTAMA (Search + Filter + Profile)
def HeaderWithSearch(page: ft.Page, on_search=None, on_sort=None, on_filter=None):
    return ft.Container(
        alignment=ft.alignment.top_center,   # nempel atas
        padding=ft.padding.only(top=0, bottom=8),
        height=60,  # fix height supaya stabil
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=SPACING["lg"],
            controls=[
                ft.Container(
                    expand=True,
                    content=SearchBar(
                        on_search=on_search,
                        on_sort=on_sort,
                        on_filter=on_filter
                    )
                ),
                ButtonProfile(page),
            ],
        )
    )


def HeaderProfileOnly(page: ft.Page):
    return ft.Container(
        alignment=ft.alignment.top_center,    
        padding=ft.padding.only(top=6, right=14, bottom=4),        
        height=60,
        content=ft.Row(
            alignment=ft.MainAxisAlignment.END,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ButtonProfile(page),
            ],
        ),
    )

import flet as ft
from views.components.side_bar import Sidebar
from views.components.search_bar import SearchBar
from views.components.button_profile import ProfileButton
from theme import SPACING


def BerandaView(page):

    return ft.Row(
        expand=True,
        spacing=0,
        controls=[
            # =============== SIDEBAR ===============
            Sidebar("beranda"),

            # =============== MAIN CONTENT AREA ===============
            ft.Container(
                expand=True,
                padding=ft.padding.only(
                    left=SPACING["lg"],
                    right=SPACING["lg"],
                ),  # ← KOMA DI SINI WAJIB ADA

                content=ft.Column(
                    expand=True,
                    spacing=SPACING["lg"],
                    controls=[

                        # ===== TOP BAR =====
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                SearchBar(),
                                ProfileButton(image_src=""),
                            ],
                        ),

                        # ===== HALAMAN KONTEN =====
                        ft.Text(
                            "Beranda",
                            style=ft.TextStyle(
                                size=20,
                                weight=ft.FontWeight.BOLD
                            )
                        ),

                        ft.Container(expand=True)
                    ],
                ),
            )
        ]
    )

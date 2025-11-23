import flet as ft
from flet import Icons
from theme import *


def Sidebar(selected="beranda", user_role="tamu", page: object = None):
    # --- ITEM MENU ---
    def menu_item(icon, label, key):
        is_active = (selected == key)

        active_bg = ft.Colors.with_opacity(0.25, "white")
        active_shadow = None

        hover_bg = ft.Colors.with_opacity(0.15, "white")
        hover_shadow = SHADOWS["elevation_1"]

        item = ft.Container(
            expand=True,
            padding=ft.padding.symmetric(vertical=8, horizontal=16),
            border_radius=RADIUS["lg"],
            bgcolor=active_bg if is_active else None,
            shadow=active_shadow if is_active else None,
            animate=300,
            animate_opacity=300,
            content=ft.Row(
                spacing=12,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Icon(icon, size=20, color="white"),
                    ft.Text(label, style=TEXT_STYLE["p2"], color="white"),
                ],
            ),
        )

        def on_hover(e):
            if not is_active:
                if e.data == "true":
                    item.bgcolor = hover_bg
                    item.shadow = hover_shadow
                else:
                    item.bgcolor = None
                    item.shadow = None
            item.update()

        item.on_hover = on_hover
        # navigation when clicked (if page provided)
        route_map = {
            "beranda": "/beranda",
            "riwayat": "/issue_report_list",
            "laporkan": "/issue_report_list",
            "dasbor": "/beranda",
        }

        if page is not None and key in route_map:
            def _on_click(e):
                try:
                    page.go(route_map[key])
                except Exception:
                    pass
            item.on_click = _on_click

        return item

    if user_role == "pemerintah":
        sidebar_menu = [
            menu_item(Icons.DASHBOARD, "Dasbor", "dasbor"),
            menu_item(Icons.HISTORY, "Riwayat", "riwayat"),
            menu_item(Icons.UPLOAD, "Laporkan", "laporkan"),
        ]
    else:  # tamu atau warga
        sidebar_menu = [
            menu_item(Icons.HOME, "Beranda", "beranda"),
            menu_item(Icons.UPLOAD, "Laporkan", "laporkan"),
            menu_item(Icons.HISTORY, "Riwayat", "riwayat"),
        ]

    # --- SIDEBAR UTAMA ---
    return ft.Container(
        width=240,
        padding=PADDING["xl"],
        bgcolor=PRIMARY[500],
        border_radius=RADIUS["lg"],
        content=ft.Column(
            spacing=20,
            controls=[
                ft.Container(
                    alignment=ft.alignment.center,
                    padding=ft.padding.only(bottom=8, top=8),
                    content=ft.Image(
                        src="assets/logo/logo-white.png",
                        width=160,
                        height=40,
                        fit=ft.ImageFit.CONTAIN,
                    ),
                ),

                ft.Column(spacing=4, controls=sidebar_menu),

                ft.Container(expand=True),
            ],
        ),
    )

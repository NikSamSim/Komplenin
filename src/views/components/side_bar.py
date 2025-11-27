import flet as ft
from flet import Icons
from theme import *
from controllers.session_controller import SessionController

def Sidebar(selected="beranda", page: object = None):

    # --- ITEM MENU FUNCTION ---
    def menu_item(icon, label, key):
        is_active = (selected == key)

        active_bg = ft.Colors.with_opacity(0.25, "white")
        hover_bg = ft.Colors.with_opacity(0.15, "white")

        item = ft.Container(
            expand=True,
            padding=ft.padding.symmetric(vertical=8, horizontal=16),
            border_radius=RADIUS["lg"],
            bgcolor=active_bg if is_active else None,
            shadow=SHADOWS["elevation_1"] if is_active else None,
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

        # Hover effect
        def on_hover(e):
            if not is_active:
                item.bgcolor = hover_bg if e.data == "true" else None
                item.shadow = SHADOWS["elevation_1"] if e.data == "true" else None
            item.update()

        item.on_hover = on_hover

        # Mapping rute navigasi
        route_map = {
            "beranda": "/beranda",
            "dashboard": "/dashboard",
            "laporkan": "/laporkan",
            "riwayat": "/issue_report_list",
        }

        if page and key in route_map:
            item.on_click = lambda e: page.go(route_map[key])

        return item

    role = SessionController.get_user_role()

    # Default menu (fallback)
    sidebar_menu = []

    if role == "government":
        sidebar_menu = [
            menu_item(Icons.HOME, "Beranda", "beranda"),
            menu_item(Icons.DASHBOARD, "Dashboard", "dashboard"),
        ]

    elif role in ["citizen", "user"]:
        sidebar_menu = [
            menu_item(Icons.HOME, "Beranda", "beranda"),
            menu_item(Icons.UPLOAD, "Laporkan", "laporkan"),
            menu_item(Icons.HISTORY, "Riwayat", "riwayat"),
        ]

    else:  
        # tamu
        sidebar_menu = [
            menu_item(Icons.HOME, "Beranda", "beranda"),
        ]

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

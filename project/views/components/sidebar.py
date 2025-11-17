import flet as ft
from flet import Icons
from theme import *


def Sidebar(selected="beranda"):
    # --- ITEM MENU ---
    def menu_item(icon, label, key):
        is_active = (selected == key)

        # ACTIVE STATE 
        active_bg = ft.Colors.with_opacity(0.25, "white")
        active_shadow = None

        # HOVER STATE 
        hover_bg = ft.Colors.with_opacity(0.15, "white")
        hover_shadow = SHADOWS["elevation_1"]   

        item = ft.Container(
            expand = True,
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
                    ft.Icon(
                        icon,
                        size=20,
                        color="white"
                    ),
                    ft.Text(
                        label,
                        style=TEXT_STYLE["p2"],
                        color="white"
                    )
                ],
            )
        )

        def on_hover(e: ft.HoverEvent):
            if not is_active:
                if e.data == "true":   
                    item.bgcolor = hover_bg
                    item.shadow = hover_shadow
                else:                   
                    item.bgcolor = None
                    item.shadow = None
            item.update()

        item.on_hover = on_hover

        return item

    # --- SIDEBAR UTAMA ---
    return ft.Container(
        width=240,
        padding=SPACING["md"],
        bgcolor=PRIMARY[500],
        border_radius=RADIUS["lg"],
        content=ft.Column(
            spacing=24,
            controls=[

                # LOGO
                ft.Container(
                    alignment=ft.alignment.center,
                    padding=ft.padding.only(bottom=10),
                    content=ft.Image(
                        src="assets/logo/logo-white.png",
                        width=160,
                        height=40,
                        fit=ft.ImageFit.CONTAIN,
                    ),
                ),

                # MENU
                ft.Column(
                    spacing=8,
                    controls=[
                        menu_item(Icons.HOME, "Beranda", "beranda"),
                        menu_item(Icons.UPLOAD, "Laporkan", "laporkan"),
                        menu_item(Icons.HISTORY, "Riwayat", "riwayat"),
                    ],
                ),

                ft.Container(expand=True),  # supaya menu tetap di atas
            ],
        ),
    )

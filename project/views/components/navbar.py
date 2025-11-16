import flet as ft
from theme import TEXT_STYLE, PRIMARY, NEUTRALS, RADIUS, SPACING, SHADOWS


def Navbar():
    return ft.Container(
        height=60,
        bgcolor="#DDDDDD",
        content=ft.Text("Navbar", color="black"),
        padding=20
    )

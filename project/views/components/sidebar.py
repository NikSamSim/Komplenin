import flet as ft
from theme import TEXT_STYLE, PRIMARY, NEUTRALS, RADIUS, SPACING, SHADOWS


def Sidebar():
    return ft.Container(
        width=220,
        bgcolor="#ECECEC",   # abu tipis
        content=ft.Text("Sidebar", color="black"),
        padding=20
    )

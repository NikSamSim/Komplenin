import flet as ft
from views.components.field_input import FieldInput
from views.components.button_icon import IconButton
from views.components.button_profile import ProfileButton
from theme import SPACING, NEUTRALS, SECONDARY


# HEADER
def HeaderWithSearch(profile_src=""):
    return ft.Row(
        expand=True,
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=SPACING["lg"],
        controls=[
            # SEARCH BAR
            ft.Container(
                expand=True,
                content=FieldInput(
                    placeholder="Cari laporan",
                    prefix_icon=ft.Icons.SEARCH,
                    icon_position="left",
                    fill_color=NEUTRALS[100],
                    text_color=NEUTRALS[800],
                    placeholder_color=NEUTRALS[300]
                ),
            ),

            # ================= FILTER + SORT =================
            ft.Row(
                spacing=10,
                controls=[
                    IconButton(ft.Icons.SWAP_VERT, on_click=lambda: print("Sort clicked")),
                    IconButton(ft.Icons.TUNE, on_click=lambda: print("Filter clicked")),
                ],
            ),

            # ================= DIVIDER =================
            ft.Container(
                width=1,
                height=36,
                bgcolor=NEUTRALS[300],
            ),

            # ================= PROFILE =================
            ProfileButton(image_src=profile_src),
        ],
    )


# ======================================================
#  HEADER DESAIN 2
#  PROFILE ONLY, RIGHT-ALIGNED
# ======================================================

def HeaderProfileOnly(profile_src=""):
    return ft.Row(
        expand=True,
        alignment=ft.MainAxisAlignment.END,  # rata kanan
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ProfileButton(image_src=profile_src),
        ],
    )

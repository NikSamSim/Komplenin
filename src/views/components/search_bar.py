import flet as ft
from theme import SPACING, NEUTRALS, SECONDARY, RADIUS
from views.components.button_icon import IconButton
from views.components.field_input import UniversalInputField


def SearchBar():
    # SEARCH FIELD
    search_field = UniversalInputField(
        placeholder="Cari laporan",
        width=None,
        icon=IconButton(
            icon=ft.Icons.SEARCH_ROUNDED,
            size=20,
            disabled=False,
            on_click=lambda e: print("search clicked!")
        ),
        icon_position="right",
        filled=True,
        stroke=False,
    )


    # SORT BUTTON
    sort_btn = IconButton(
        icon=ft.Icons.SWAP_VERT,
        size=20,
        on_click=lambda: print("Sort clicked"),
    )

    # FILTER BUTTON
    filter_btn = IconButton(
        icon=ft.Icons.TUNE,
        size=20,
        on_click=lambda: print("Filter clicked"),
    )

    # DIVIDER VERTICAL
    divider = ft.Container(
        width=1,
        height=30,
        bgcolor=NEUTRALS[300],
        margin=ft.margin.symmetric(horizontal=SPACING["sm"])
    )

    # WRAPPER SEARCH AREA
    return ft.Row(
        expand=True,
        spacing=SPACING["lg"],
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            # SEARCH FIELD (expand)
            ft.Container(
                expand=True,
                content=search_field,
            ),

            # SORT
            sort_btn,

            # FILTER
            filter_btn,

            # DIVIDER
            divider,
        ]
    )

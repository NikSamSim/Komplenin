# views/components/search_bar.py
import flet as ft
from theme import *
from views.components.button_icon import IconButton
from views.components.dropdown import StyledDropdown

def SearchBar(on_search=None, on_sort=None, on_filter=None):
    """
    SearchBar component dengan callback functions
    
    Args:
        on_search: callback ketika search berubah (query: str)
        on_sort: callback ketika sort berubah (value: str)
        on_filter: callback ketika filter diklik ()
    """
    
    def handle_search_change(e):
        """Internal handler untuk search change"""
        if on_search:
            on_search(e.control.value)
    
    def handle_sort_change(e):
        """Internal handler untuk sort change"""
        if on_sort and e.control.value:
            on_sort(e.control.value)
    
    def handle_filter_click(e):
        """Internal handler untuk filter click"""
        if on_filter:
            on_filter()
    
    # SEARCH FIELD
    search_field = ft.SearchBar(
        bar_bgcolor=NEUTRALS[100],         
        bar_elevation=0,                   
        view_elevation=0,
        bar_padding=ft.padding.only(left=16, right=16),
        bar_hint_text="Cari laporan",  
        bar_hint_text_style=ft.TextStyle(
            color=NEUTRALS[400],     
            size=14,
            weight=FONT_WEIGHT["regular"],
            font_family="Poppins",
        ),
        bar_shape=ft.RoundedRectangleBorder(radius=9999), 
        divider_color="transparent",
        bar_overlay_color="transparent",
        bar_trailing=None,               
        controls=[],                       
        bar_leading=ft.Icon(               
            ft.Icons.SEARCH_ROUNDED,
            size=20,
            color=NEUTRALS[400]
        ),
        bar_text_style=ft.TextStyle(
            color=NEUTRALS[800],     
            size=14,
            weight=FONT_WEIGHT["regular"],
            font_family="Poppins",
        ),
        on_change=handle_search_change,  # Tambahkan callback
    )

    # SORT BUTTON
    sort_btn = StyledDropdown(
        options=["Terpopuler", "Terbaru", "Terlama", "Paling Banyak Komentar"],
        selected_icon=ft.Icon(ft.Icons.SWAP_VERT_ROUNDED, color=NEUTRALS[400]),
        trailing_icon=ft.Icon(ft.Icons.SWAP_VERT_ROUNDED, color=NEUTRALS[400]),
        menu_width=240,
        border_color="white",
        value=None,
        text_color="white",
        on_change=handle_sort_change,  # Tambahkan callback
    )

    # FILTER BUTTON
    filter_btn = IconButton(
        icon=ft.Icons.TUNE,
        size=20,
        on_click=handle_filter_click,  # Tambahkan callback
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
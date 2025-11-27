import flet as ft
from theme import *


def StyledDropdown(
    value=None,
    icon=None,
    options=None,             
    option_color=NEUTRALS[500],    
    menu_width=200,    
    width=200,
    radius=50,
    text_color="",
    bg_color="white",
    fill_color = "white",
    border_color=None,
    label_text= "",
    selected_icon=None,
    trailing_icon=None,
    on_change = None
):
    options = options or []

    # Build dropdown options with styled text
    def get_options():
        opts = []
        for opt in options:
            opts.append(
                ft.DropdownOption(

                    key=opt,
                    content=ft.Text(
                        value=opt.capitalize(),
                        size=14,
                        color=option_color,          
                        font_family="Poppins",
                        weight=FONT_WEIGHT["medium"],
                    ),
                )
            )
        return opts

    dropdown = ft.Dropdown(
        value=value,
        leading_icon=icon,
        autofocus=True,
        width=width,
        label= label_text,
        border_radius=radius,
        border_color=border_color,
        bgcolor=bg_color,
        focused_border_color=border_color,
        color=text_color,
        menu_width=menu_width,
        filled=True,
        fill_color=fill_color,
        enable_filter=True,
        enable_search=True,
        text_style=ft.TextStyle(
            size=14,
            color=NEUTRALS[500],
            font_family="Poppins",
            weight=FONT_WEIGHT["medium"],
        ),
        options=get_options(),  

        selected_trailing_icon=selected_icon,
        trailing_icon=trailing_icon,  
        on_change=on_change        
    )


    return dropdown

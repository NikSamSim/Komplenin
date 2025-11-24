import flet as ft
from theme import NEUTRALS, SECONDARY, RADIUS, TEXT_STYLE, SHADOWS


class UniversalInputField(ft.Container):
    def __init__(
        self,
        placeholder="",
        value="",
        width=None,
        height=None,
        filled=True,
        stroke=False,
        icon=None,
        icon_position="left",
        on_change=None,
        text_size=None,
        border_color=None,
        password=False, 
        can_reveal_password=True,
        content_padding=ft.padding.symmetric(vertical=8, horizontal=20),
    ):

        super().__init__()

        self.filled = filled
        self.stroke = stroke
        self.icon = icon
        self.icon_position = icon_position
        self.on_change = on_change

        # STYLE
        self.bgcolor = NEUTRALS[100] if filled else None
        self.border_radius = RADIUS["lg"]
        self.border = ft.border.all(
            1,
            border_color if border_color else (NEUTRALS[300] if stroke else "transparent"),
        )

        # ICON CONTROL
        self.icon_control = None
        if icon:
            if isinstance(icon, ft.Control):
                self.icon_control = ft.Container(
                    content=icon,
                    alignment=ft.alignment.center,
                    padding=ft.padding.only(left=12, right=12)
                )

            else:
                self.icon_control = ft.Container(
                    content=ft.Icon(icon, size=20, color=NEUTRALS[500]),
                    alignment=ft.alignment.center,
                    padding=ft.padding.only(left=12, right=12)
                )

        # TEXT FIELD
        self.text_field = ft.TextField(
            value=value,
            hint_text=placeholder,
            hint_style=ft.TextStyle(
                color=NEUTRALS[300],
                size=text_size or TEXT_STYLE["p2"].size,
            ),
            text_style=ft.TextStyle(
                color=NEUTRALS[800],
                size=text_size or TEXT_STYLE["p2"].size,
            ),
            border_color="transparent",
            bgcolor="transparent",
            content_padding=content_padding,
            expand=True,
            on_change=lambda e: on_change(e.value) if on_change else None,
        )

        # [DITAMBAHKAN] Mengaktifkan masking dan tombol reveal password
        self.text_field.password = password
        self.text_field.can_reveal_password = can_reveal_password

        # BUILD LAYOUT
        controls = []

        if self.icon_control and icon_position == "left":
            controls.append(self.icon_control)

        controls.append(self.text_field)

        if self.icon_control and icon_position == "right":
            controls.append(self.icon_control)

        self.content = ft.Row(
            controls=controls,
            alignment=ft.MainAxisAlignment.START,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )

        self.width = width
        self.height = height

    @property
    def value(self):
        return self.text_field.value

    @value.setter
    def value(self, val):
        self.text_field.value = val

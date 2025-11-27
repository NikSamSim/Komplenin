import flet as ft
from theme import NEUTRALS, SECONDARY, RADIUS, TEXT_STYLE, SHADOWS, ERROR

class UniversalInputField(ft.Column):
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
        
        # Simpan state warna border default
        self.default_border_color = border_color if border_color else (NEUTRALS[300] if stroke else "transparent")
        
        self.width = width
        self.spacing = 4 
        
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
            on_change=lambda e: self._handle_change(e.control.value, on_change), 
            password=password,
            can_reveal_password=can_reveal_password
        )

        # BUILD INPUT BOX ROW
        input_controls = []
        if self.icon_control and icon_position == "left":
            input_controls.append(self.icon_control)
        input_controls.append(self.text_field)
        if self.icon_control and icon_position == "right":
            input_controls.append(self.icon_control)

        self.input_box = ft.Container(
            height=height,
            bgcolor=NEUTRALS[100] if filled else None,
            border_radius=RADIUS["lg"],
            border=ft.border.all(1, self.default_border_color),
            content=ft.Row(
                controls=input_controls,
                alignment=ft.MainAxisAlignment.START,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            )
        )

        # ERROR TEXT (Default Hidden)
        self.error_text_control = ft.Text(
            value="",
            color=ERROR[500], 
            size=11,
            weight=ft.FontWeight.W_500,
            visible=False
        )

        # Tambahkan ke Column utama
        self.controls = [self.input_box, self.error_text_control]

    def _handle_change(self, val, original_on_change):
        # Jika user mengetik dan sedang ada error, hilangkan error
        if self.error_text_control.visible:
            self.error_text = "" # Ini akan memanggil setter error_text di bawah
            
        if original_on_change:
            original_on_change(val)

    @property
    def value(self):
        return self.text_field.value

    @value.setter
    def value(self, val):
        self.text_field.value = val
        self.text_field.update() 

    @property
    def error_text(self):
        return self.error_text_control.value

    @error_text.setter
    def error_text(self, message):
        if message:
            self.error_text_control.value = message
            self.error_text_control.visible = True
            self.input_box.border = ft.border.all(1, ERROR[500])
        else:
            self.error_text_control.value = ""
            self.error_text_control.visible = False
            self.input_box.border = ft.border.all(1, self.default_border_color)
        self.update()
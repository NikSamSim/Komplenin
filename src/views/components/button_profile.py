import flet as ft
from theme import NEUTRALS, PRIMARY, TEXT_STYLE, SHADOWS
from controllers.session_controller import SessionController

class ButtonProfile(ft.Container):
    def __init__(self, page: ft.Page):
        super().__init__()
        self.page = page
        self.current_user = SessionController.get_user()
        self.role = SessionController.get_user_role()
        self._setup_ui()

    def _setup_ui(self):
        if self.current_user:
            img_src = self.current_user.get_image_path()
            initial = (self.current_user.get_name()[0].upper()
                       if self.current_user.get_name()
                       else "G")
        else:
            img_src = None
            initial = "?"

        avatar = ft.CircleAvatar(
            radius=20,
            bgcolor=PRIMARY[100],
            foreground_image_src=img_src if img_src else None,
            content=(
                ft.Text(initial, color=PRIMARY[600], weight=ft.FontWeight.BOLD)
                if not img_src else None
            ),
        )

        avatar_container = ft.Container(
            content=avatar,
            padding=2,
            border=ft.border.all(2, "white"),
            border_radius=50,
            shadow=SHADOWS["elevation_1"],
        )

        if self.role == "guest":
            menu_items = [
                ft.PopupMenuItem(
                    icon=ft.Icons.LOGIN_ROUNDED,
                    text="Masuk",
                    on_click=lambda _: self.page.go("/login")
                )
            ]

            self.content = ft.PopupMenuButton(
                content=avatar_container,
                items=menu_items,
                tooltip="Masuk ke Akun",
                menu_position=ft.PopupMenuPosition.UNDER,
                bgcolor="white",
                elevation=4,
            )
            return
        menu_items = [
            ft.PopupMenuItem(
                icon=ft.Icons.PERSON_ROUNDED,
                text="Profil Saya",
                on_click=lambda _: self.page.go("/profile"),
            ),
            ft.PopupMenuItem(),  # separator
            ft.PopupMenuItem(
                text="Keluar",
                icon=ft.Icons.LOGOUT_ROUNDED,
                on_click=self._handle_logout,
            ),
        ]

        self.content = ft.PopupMenuButton(
            content=avatar_container,
            items=menu_items,
            tooltip="Akun Saya",
            menu_position=ft.PopupMenuPosition.UNDER,
            bgcolor="white",
            elevation=4,
        )

    def _handle_logout(self, e):
        SessionController.logout()

        self.page.snack_bar = ft.SnackBar(
            content=ft.Text("Berhasil keluar"),
            bgcolor="green"
        )
        self.page.snack_bar.open = True
        self.page.update()

        self.page.go("/login")

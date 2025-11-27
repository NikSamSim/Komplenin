import flet as ft
from theme import NEUTRALS, PRIMARY, TEXT_STYLE, SHADOWS, SECONDARY, SPACING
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

        avatar = ft.Container(
            width=40,
            height=40,
            border_radius=9999,
            bgcolor=PRIMARY[100],
            clip_behavior=ft.ClipBehavior.HARD_EDGE,
            content=(
                ft.Image(
                    src=img_src,
                    width=40,
                    height=40,
                    fit=ft.ImageFit.COVER,
                )
                if img_src else
                ft.Text(
                    initial,
                    size=18,
                    color=PRIMARY[600],
                    weight=ft.FontWeight.BOLD,
                )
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
                    content=ft.Row(
                        spacing=10,
                        controls=[
                            ft.Icon(ft.Icons.LOGIN_ROUNDED, size=18, color=SECONDARY[500]),
                            ft.Text("Masuk", color=NEUTRALS[700], size=14),
                        ],
                    ),
                    on_click=lambda _: self.page.go("/login")
                )
            ]

            self.content = ft.PopupMenuButton(
                content=avatar_container,
                items=menu_items,
                icon_color = SECONDARY[900],
                icon_size = 20,
                tooltip="Masuk ke Akun",
                menu_position=ft.PopupMenuPosition.UNDER,
                bgcolor="white",
                elevation=4,
                
            )
            return
        menu_items = [
            ft.PopupMenuItem(
                content=ft.Row(
                        spacing=10,
                        controls=[
                            ft.Icon(ft.Icons.PERSON_ROUNDED, size=18, color=SECONDARY[500]),
                            ft.Text("Profil Saya", color=NEUTRALS[700], size=14),
                        ],
                    ),
                on_click=lambda _: self.page.go("/profile"),
            ),
            
            ft.PopupMenuItem(
                content=ft.Row(
                        spacing=10,
                        controls=[
                            ft.Icon(ft.Icons.LOGOUT_ROUNDED, size=18, color=SECONDARY[500]),
                            ft.Text("Keluar", color=NEUTRALS[700], size=14),
                        ],
                    ),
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

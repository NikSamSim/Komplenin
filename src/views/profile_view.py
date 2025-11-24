import flet as ft
from theme import NEUTRALS, PRIMARY, SPACING, TEXT_STYLE, RADIUS, SHADOWS
from views.components.side_bar import Sidebar
from views.components.button_box import ButtonBox
from controllers.session_controller import SessionController


class ProfileView(ft.Container):
    def __init__(self, page: ft.Page):
        super().__init__()
        self.page = page
        self.expand = True
        self.bgcolor = NEUTRALS[50]
        self.padding = ft.padding.all(20)

        self.current_user = SessionController.get_user()
        self.role_mode = self._determine_role()

        self.content = ft.Row(
            expand=True,
            spacing=24,
            controls=[
                Sidebar(selected="profile", user_role=self._sidebar_role(), page=page),
                self._build_profile_area(),
            ],
        )

    def _sidebar_role(self):
        if self.role_mode == "government":
            return "pemerintah"
        if self.role_mode == "citizen":
            return "warga"
        return "tamu"

    def _determine_role(self):
        if not self.current_user:
            return "guest"
        if self.current_user.get_role() == "government":
            return "government"
        return "citizen"

    def _build_profile_area(self):
        header = self._build_profile_header()

        body_controls = [header]
        if self.role_mode == "guest":
            body_controls.append(self._build_guest_placeholder())
        else:
            body_controls.append(self._build_data_card())
            body_controls.append(self._build_logout_button())

        return ft.Container(
            expand=True,
            bgcolor="white",
            border_radius=RADIUS["lg"],
            shadow=SHADOWS["elevation_1"],
            padding=ft.padding.symmetric(horizontal=40, vertical=32),
            content=ft.Column(
                expand=True,
                spacing=SPACING["lg"],
                controls=body_controls,
            ),
        )

    def _build_profile_header(self):
        name = "-"
        subtitle = "Tamu"
        avatar_src = "assets/images/default_profile.png"

        if self.current_user:
            name = self.current_user.get_name() or "-"
            avatar_src = self.current_user.get_image_path() or avatar_src
            if self.role_mode == "government":
                subtitle = "Akun Pemerintah"
            elif self.role_mode == "citizen":
                subtitle = "Warga Komplenin"

        profile_avatar = ft.CircleAvatar(
            radius=40,
            bgcolor=PRIMARY[100],
            foreground_image_src=avatar_src if avatar_src else None,
            content=None if avatar_src else ft.Icon(ft.Icons.PERSON, color="white"),
        )

        edit_button = ft.IconButton(
            icon=ft.Icons.EDIT_ROUNDED,
            icon_color=PRIMARY[500],
            on_click=lambda e: None,  # hook when edit profile is available
            tooltip="Edit Profil",
        )

        return ft.Column(
            spacing=16,
            controls=[
                ft.Text("Profil", style=TEXT_STYLE["t3"], color=NEUTRALS[900]),
                ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=24,
                    controls=[
                        profile_avatar,
                        ft.Column(
                            spacing=4,
                            alignment=ft.MainAxisAlignment.CENTER,
                            controls=[
                                ft.Text(name, style=TEXT_STYLE["t4"], color=NEUTRALS[900]),
                                ft.Text(subtitle, style=TEXT_STYLE["p3"], color=NEUTRALS[500]),
                            ],
                        ),
                        ft.Container(expand=True),
                        edit_button if self.current_user else ft.Container(),
                    ],
                ),
            ],
        )

    def _build_data_card(self):
        if self.role_mode == "government":
            title = "Data Pemerintah"
            fields = [
                ("ID Pemerintah", self.current_user.get_government_id() if self.current_user else "-"),
            ]
        else:  # citizen
            title = "Data Diri Pribadi"
            fields = [
                ("Nama Lengkap", self.current_user.get_name() if self.current_user else "-"),
                ("NIK", self.current_user.get_national_id() if self.current_user else "-"),
                ("Nomor KK", self.current_user.get_family_card_id() if self.current_user else "-"),
                (
                    "Peran Pengguna",
                    "Warga" if self.role_mode == "citizen" else "Pemerintah",
                ),
            ]

        grid_items = [
            ft.Container(
                width=220,
                content=self._info_block(label, value),
            )
            for label, value in fields
        ]

        return ft.Container(
            bgcolor=NEUTRALS[100],
            border_radius=RADIUS["lg"],
            padding=ft.padding.symmetric(horizontal=28, vertical=24),
            content=ft.Column(
                spacing=20,
                controls=[
                    ft.Text(title, style=TEXT_STYLE["t5"], color=NEUTRALS[800]),
                    ft.Row(
                        wrap=True,
                        spacing=40,
                        run_spacing=24,
                        controls=grid_items,
                    ),
                ],
            ),
        )

    def _info_block(self, label, value):
        return ft.Column(
            spacing=4,
            controls=[
                ft.Text(label, style=TEXT_STYLE["p4"], color=NEUTRALS[500]),
                ft.Text(value or "-", style=TEXT_STYLE["t6"], color=NEUTRALS[900]),
            ],
        )

    def _build_logout_button(self):
        def _handle_logout(_):
            SessionController.logout()
            try:
                self.page.go("/")
            except Exception:
                pass

        return ft.Container(
            alignment=ft.alignment.center_left,
            content=ButtonBox(
                text="Keluar",
                width=160,
                radius=RADIUS["md"],
                icon_left=ft.Icons.LOGOUT_ROUNDED,
                on_click=lambda: _handle_logout(None),
            ),
        )

    def _build_guest_placeholder(self):
        # Placeholder so the guest mode can be filled in later as requested.
        return ft.Container(
            bgcolor=NEUTRALS[100],
            border_radius=RADIUS["lg"],
            padding=ft.padding.all(32),
            content=ft.Column(
                spacing=12,
                controls=[
                    ft.Text("Guest Mode", style=TEXT_STYLE["t5"], color=NEUTRALS[800]),
                    ft.Text(
                        "Silakan lengkapi tampilan untuk tamu di sini.",
                        style=TEXT_STYLE["p3"],
                        color=NEUTRALS[500],
                    ),
                ],
            ),
        )


import flet as ft
from theme import NEUTRALS, PRIMARY, SPACING, TEXT_STYLE, RADIUS, SHADOWS, SECONDARY
from views.components.button_box import ButtonBox
from controllers.session_controller import SessionController
from controllers.authentication_controller import AuthenticationController 
from views.components.header import HeaderProfileOnly
import os

class ProfileView(ft.Container):
    def __init__(self, page: ft.Page):
        super().__init__()
        self.page = page
        self.expand = True

        self.current_user = SessionController.get_user()
        self.role_mode = self._determine_role()

        self.file_picker = ft.FilePicker(on_result=self.on_file_picked)
        self.page.overlay.append(self.file_picker)
        
        self.profile_avatar = ft.Container(
            width=80,
            height=80,
            border_radius=9999,
            bgcolor=PRIMARY[100],
            clip_behavior=ft.ClipBehavior.HARD_EDGE,
            content=ft.Icon(ft.Icons.PERSON, color="white", size=40),
        )

        self.btn_delete_photo = ft.IconButton(
            icon=ft.Icons.DELETE_OUTLINE_ROUNDED,
            icon_color="red",
            tooltip="Hapus Foto Profil",
            visible=False,
            on_click=self._handle_delete_photo
        )
        
        self.header = HeaderProfileOnly(page)

        self.content = ft.Column(
            expand=True,
            spacing=SPACING["lg"],
            controls=[
                self.header,
                self._build_profile_area()
            ]
        )
        
        self._update_avatar_display()
    
    def _determine_role(self):
        if not self.current_user: return "guest"
        if self.current_user.get_role() == "government": return "government"
        return "citizen"

    def on_file_picked(self, e):
        if e.files and len(e.files) > 0:
            file_path = e.files[0].path
            self.page.snack_bar = ft.SnackBar(ft.Text("Mengunggah foto..."))
            self.page.snack_bar.open = True
            self.page.update()

            result = AuthenticationController.update_profile_picture(file_path)
            
            if result["ok"]:
                self.current_user = SessionController.get_user()
                self._update_avatar_display()
                self.page.snack_bar = ft.SnackBar(ft.Text("Foto berhasil diubah!"), bgcolor="green")
            else:
                self.page.snack_bar = ft.SnackBar(ft.Text(f"Gagal: {result['message']}"), bgcolor="red")
            
            self.page.snack_bar.open = True
            self.page.update()

    def _handle_delete_photo(self, e):
        result = AuthenticationController.delete_profile_picture()
        
        if result["ok"]:
            self.current_user = SessionController.get_user()
            self._update_avatar_display()
            self.page.snack_bar = ft.SnackBar(ft.Text(result["message"]), bgcolor="green")
        else:
            self.page.snack_bar = ft.SnackBar(ft.Text(f"Gagal: {result['message']}"), bgcolor="red")
        
        self.page.snack_bar.open = True
        self.page.update()
    
    def _update_avatar_display(self):
        if not self.current_user:
            return
        
        path = self.current_user.get_image_path()
        if path and os.path.exists(path):
            self.profile_avatar.content = ft.Image(
                src=path,
                width=80,
                height=80,
                fit=ft.ImageFit.COVER,
                gapless_playback=True
            )
            self.btn_delete_photo.visible = True
        else:
            self.profile_avatar.content = ft.Icon(
                ft.Icons.PERSON,
                color="white",
                size=40
            )
            self.btn_delete_photo.visible = False

        if self.profile_avatar.page: self.profile_avatar.update()
        if self.btn_delete_photo.page: self.btn_delete_photo.update()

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
        if self.current_user:
            name = self.current_user.get_name() or "-"
            if self.role_mode == "government": subtitle = "Akun Pemerintah"
            elif self.role_mode == "citizen": subtitle = "Warga Komplenin"

        edit_button = ft.IconButton(
            icon=ft.Icons.EDIT_ROUNDED,
            icon_color=SECONDARY[500],
            on_click=lambda _: self.file_picker.pick_files(allow_multiple=False, allowed_extensions=["jpg", "png", "jpeg"]),
            tooltip="Ganti Foto Profil",
        )

        action_controls = []
        if self.current_user:
            action_controls.append(edit_button)
            action_controls.append(self.btn_delete_photo)

        return ft.Column(
            spacing=16,
            controls=[
                ft.Text("Profil", style=TEXT_STYLE["t3"], color=NEUTRALS[900]),
                ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=24,
                    tight=True,
                    controls=[
                        self.profile_avatar,
                        ft.Column(spacing=4, alignment=ft.MainAxisAlignment.CENTER, controls=[
                            ft.Text(name, style=TEXT_STYLE["t4"], color=NEUTRALS[900]), 
                            ft.Text(subtitle, style=TEXT_STYLE["p3"], color=NEUTRALS[500])
                        ]),
                        ft.Container(expand=True),
                        ft.Row(spacing=0, controls=action_controls),
                    ],
                ),
            ],
        )

    def _build_data_card(self):
        if self.role_mode == "government":
            title = "Data Pemerintah"
            fields_layout = ft.Row(
                wrap=True,
                spacing=40,
                run_spacing=24,
                controls=[
                    ft.Container(
                        width=220,
                        content=self._info_block("ID Pemerintah", self.current_user.get_government_id() if self.current_user else "-")
                    )
                ]
            )
        else:
            title = "Data Diri Pribadi"
            fields_layout = ft.Column(
                spacing=24,
                controls=[
                    ft.Row(
                        spacing=40,
                        controls=[
                            ft.Container(
                                width=220,
                                content=self._info_block("Nama Lengkap", self.current_user.get_name())
                            ),
                            ft.Container(
                                width=220,
                                content=self._info_block("Nomor KK", self.current_user.get_family_card_id())
                            ),
                        ],
                    ),
                    ft.Row(
                        spacing=40,
                        controls=[
                            ft.Container(
                                width=220,
                                content=self._info_block("NIK", self.current_user.get_national_id())
                            ),
                            ft.Container(
                                width=220,
                                content=self._info_block(
                                    "Peran Pengguna",
                                    "Warga" if self.role_mode == "citizen" else "Pemerintah"
                                )
                            ),
                        ],
                    ),
                ],
            )

        return ft.Container(
            bgcolor=NEUTRALS[100],
            border_radius=RADIUS["lg"],
            padding=ft.padding.symmetric(horizontal=28, vertical=24),
            content=ft.Column(
                spacing=20,
                controls=[
                    ft.Text(title, style=TEXT_STYLE["t5"], color=NEUTRALS[800]),
                    fields_layout
                ]
            )
        )

    def _info_block(self, label, value):
        return ft.Column(spacing=4, controls=[
            ft.Text(label, style=TEXT_STYLE["p4"], color=NEUTRALS[500]), 
            ft.Text(value or "-", style=TEXT_STYLE["t6"], color=NEUTRALS[900])
        ])

    def _build_logout_button(self):
        def _handle_logout(_):
            SessionController.logout()
            try: self.page.go("/")
            except: pass
        return ft.Container(
            alignment=ft.alignment.center_left, 
            content=ButtonBox(
                text="Keluar", 
                width=160, 
                radius=RADIUS["md"], 
                icon_left=ft.Icons.LOGOUT_ROUNDED, 
                on_click=lambda: _handle_logout(None)
            )
        )

    def _build_guest_placeholder(self):
        return ft.Container(
            bgcolor=NEUTRALS[100], 
            border_radius=RADIUS["lg"], 
            padding=ft.padding.all(32), 
            content=ft.Column(spacing=12, controls=[
                ft.Text("Guest Mode", style=TEXT_STYLE["t5"], color=NEUTRALS[800]), 
                ft.Text("Silakan lengkapi tampilan untuk tamu di sini.", style=TEXT_STYLE["p3"], color=NEUTRALS[500])
            ])
        )

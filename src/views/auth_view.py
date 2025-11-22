import flet as ft
from theme import *
from controllers.authentication_controller import AuthenticationController
from controllers.session_controller import SessionController

class AuthView(ft.Container):
    def __init__(self, page: ft.Page):
        super().__init__()
        self.page = page
        self.expand = True
        self.bgcolor = BASE["white"]
        
        self.current_view = "landing" 
        
        self.form_data = {
            "name": "", "nik": "", "kk": "", "mother_name": "", 
            "password": "", "confirm_password": "",
            "govt_id": ""
        }

        self._refresh_layout()

    def _refresh_layout(self):
        """Helper internal: Memperbarui konten self.content tanpa memanggil self.update()"""
        self.content = ft.Container(
            padding=0,
            content=self._get_content_by_state()
        )

    def update_view(self):
        """Mengganti konten dan memaksa redraw"""
        self._refresh_layout()
        self.update()

    def change_state(self, new_state):
        """Mengubah state tampilan"""
        if new_state in ["landing", "register_1", "login_citizen"]:
            SessionController.logout()
            
        self.current_view = new_state
        self.update_view()

    def _get_content_by_state(self):
        if self.current_view == "landing":
            return self.landing_page()
        elif self.current_view == "login_citizen":
            return self.login_citizen_form()
        elif self.current_view == "login_govt":
            return self.login_govt_form()
        elif self.current_view.startswith("register"):
            return self.register_form()
        elif self.current_view.startswith("forgot"):
            return self.forgot_password_form()
        return ft.Container()

    # --- PAGES ---

    def landing_page(self):
        return ft.Row(
            expand=True,
            controls=[
                ft.Container(
                    expand=5,
                    padding=PADDING["xxl"],
                    bgcolor=BASE["white"],
                    content=ft.Column(
                        alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.START,
                        spacing=SPACING["lg"],
                        controls=[
                            ft.Image(src="assets/logo/logo-main.png", width=150),
                            ft.Text("Selamat Datang!", style=TEXT_STYLE["t1"], color=PRIMARY[900]),
                            ft.Text(
                                "Pilih peran Anda untuk mulai berkontribusi dalam mewujudkan lingkungan yang lebih baik.",
                                style=TEXT_STYLE["p1"], color=NEUTRALS[500], width=400
                            ),
                            ft.Column(
                                spacing=SPACING["md"],
                                controls=[
                                    self._build_button("Warga", PRIMARY[500], lambda e: self.change_state("login_citizen")),
                                    self._build_button("Pemerintah", PRIMARY[500], lambda e: self.change_state("login_govt")),
                                    self._build_button("Sebagai Tamu", NEUTRALS[500], lambda e: self.page.go("/issue_report_list")), 
                                ]
                            )
                        ]
                    )
                ),
                ft.Container(
                    expand=4,
                    bgcolor=PRIMARY[600],
                    padding=PADDING["xxl"],
                    content=ft.Column(
                        alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.END,
                        controls=[
                            ft.Text("Untuk Kota\nYang Lebih\nBaik", 
                                   style=TEXT_STYLE["t1"], 
                                   color=BASE["white"], 
                                   text_align=ft.TextAlign.RIGHT,
                                   size=64)
                        ]
                    )
                )
            ]
        )

    def login_citizen_form(self):
        self.nik_field = self._build_textfield("NIK", "Masukkan NIK Anda")
        self.pass_field = self._build_textfield("Kata Sandi", "Masukkan Kata Sandi", is_password=True)

        return self._build_auth_layout(
            title="Masuk",
            subtitle="Masuk untuk mengakses akun Komplenin Anda",
            controls=[
                self.nik_field,
                self.pass_field,
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Checkbox(label="Ingat Saya", label_style=TEXT_STYLE["p3"]),
                        ft.TextButton("Lupa Kata Sandi?", on_click=lambda e: self.change_state("forgot_1"))
                    ]
                ),
                self._build_button("Masuk", PRIMARY[500], self.handle_login_citizen),
                self._build_link_text("Tidak memiliki akun?", "Buat Akun", lambda e: self.change_state("register_1"))
            ],
            on_back=lambda e: self.change_state("landing")
        )

    def login_govt_form(self):
        self.govt_id_field = self._build_textfield("ID Pemerintah", "Masukkan ID Pemerintah")
        self.pass_field = self._build_textfield("Kata Sandi", "Masukkan Kata Sandi", is_password=True)

        return self._build_auth_layout(
            title="Masuk (Pemerintah)",
            subtitle="Akses khusus pegawai pemerintahan kota",
            controls=[
                self.govt_id_field,
                self.pass_field,
                self._build_button("Masuk", PRIMARY[500], self.handle_login_govt),
            ],
            on_back=lambda e: self.change_state("landing")
        )

    def register_form(self):
        step = int(self.current_view.split("_")[1])
        controls = []
        btn_text = "Lanjut"
        btn_action = None

        if step == 1:
            self.reg_name = self._build_textfield("Nama Lengkap", "Nama sesuai KTP", value=self.form_data["name"])
            self.reg_nik = self._build_textfield("NIK", "Nomor Induk Kependudukan", value=self.form_data["nik"])
            controls = [self.reg_name, self.reg_nik]
            btn_action = lambda e: self.handle_register_step_1()
        elif step == 2:
            self.reg_kk = self._build_textfield("Nomor KK", "Nomor Kartu Keluarga", value=self.form_data["kk"])
            self.reg_mother = self._build_textfield("Nama Ibu Kandung", "Sesuai Kartu Keluarga", value=self.form_data["mother_name"])
            controls = [self.reg_kk, self.reg_mother]
            btn_action = lambda e: self.handle_register_step_2_and_validate() 
        elif step == 3:
            self.reg_pass = self._build_textfield("Buat Kata Sandi", "Minimal 8 karakter", is_password=True)
            self.reg_confirm = self._build_textfield("Konfirmasi Kata Sandi", "Ulangi kata sandi", is_password=True)
            controls = [self.reg_pass, self.reg_confirm]
            btn_text = "Daftar"
            btn_action = lambda e: self.handle_register_final()

        return self._build_auth_layout(
            title="Buat Akun",
            subtitle="Mari persiapkan akun Anda",
            controls=[
                self._build_stepper(step, 3),
                ft.Column(spacing=SPACING["md"], controls=controls),
                self._build_button(btn_text, PRIMARY[500], btn_action),
                self._build_link_text("Sudah punya akun?", "Masuk", lambda e: self.change_state("login_citizen"))
            ],
            on_back=lambda e: self.change_state(f"register_{step-1}" if step > 1 else "login_citizen")
        )

    def forgot_password_form(self):
        step = int(self.current_view.split("_")[1])
        if step == 1:
            self.forgot_nik = self._build_textfield("NIK", "Nomor Induk Kependudukan")
            self.forgot_mother = self._build_textfield("Nama Ibu Kandung", "Untuk verifikasi keamanan")
            return self._build_auth_layout(
                title="Lupa Kata Sandi",
                subtitle="Konfirmasi identitas Anda untuk memulihkan kata sandi",
                controls=[
                    self.forgot_nik, 
                    self.forgot_mother,
                    self._build_button("Verifikasi", PRIMARY[500], self.handle_forgot_validate)
                ],
                on_back=lambda e: self.change_state("login_citizen")
            )
        elif step == 2:
            self.forgot_pass = self._build_textfield("Kata Sandi Baru", "Buat sandi baru", is_password=True)
            self.forgot_confirm = self._build_textfield("Konfirmasi Kata Sandi", "Ulangi sandi baru", is_password=True)
            return self._build_auth_layout(
                title="Ubah Kata Sandi",
                subtitle="Silakan atur kata sandi baru untuk akun Anda",
                controls=[
                    self.forgot_pass,
                    self.forgot_confirm,
                    self._build_button("Ubah", PRIMARY[500], self.handle_forgot_final)
                ],
                on_back=lambda e: self.change_state("forgot_1")
            )

    # --- HANDLERS ---

    def show_snack(self, message, is_error=False):
        if self.page:
            self.page.snack_bar = ft.SnackBar(
                content=ft.Text(message),
                bgcolor=ERROR[500] if is_error else SUCCESS[500]
            )
            self.page.snack_bar.open = True
            self.page.update()

    def handle_login_citizen(self, e):
        SessionController.logout()
        res = AuthenticationController.login_as_citizen(self.nik_field.value, self.pass_field.value)
        self._handle_auth_response(res)

    def handle_login_govt(self, e):
        SessionController.logout()
        res = AuthenticationController.login_as_government(self.govt_id_field.value, self.pass_field.value)
        self._handle_auth_response(res)

    def _handle_auth_response(self, res):
        """Menangani respon login dan mengarahkan user berdasarkan role"""
        if res["ok"]:
            self.show_snack(res["message"])
            
            # Routing Berdasarkan Role
            user = SessionController.get_user()
            if user and user.get_role() == "government":
                self.page.go("/beranda") # Pemerintah ke Beranda
            else:
                self.page.go("/issue_report_list") # Warga ke Riwayat (atau List Laporan)
                
        else:
            self.show_snack(res["message"], is_error=True)

    def handle_register_step_1(self):
        self.form_data["name"] = self.reg_name.value
        self.form_data["nik"] = self.reg_nik.value
        if not self.form_data["name"] or not self.form_data["nik"]:
            self.show_snack("Semua field wajib diisi", True)
            return
        self.change_state("register_2")

    def handle_register_step_2_and_validate(self):
        self.form_data["kk"] = self.reg_kk.value
        self.form_data["mother_name"] = self.reg_mother.value
        
        res = AuthenticationController.validate_registration(
            name=self.form_data["name"],
            national_id=self.form_data["nik"],
            family_card_id=self.form_data["kk"],
            mother_name=self.form_data["mother_name"]
        )
        
        if res["ok"]:
            self.show_snack("Data Valid. Silakan buat password.")
            self.change_state("register_3")
        else:
            self.show_snack(res["message"], True)

    def handle_register_final(self):
        res = AuthenticationController.update_password_after_registration_validation(
            self.reg_pass.value, 
            self.reg_confirm.value
        )
        
        if res["ok"]:
            self.show_snack("Registrasi Berhasil! Silakan Masuk.")
            self.change_state("login_citizen")
        else:
            self.show_snack(res["message"], True)

    def handle_forgot_validate(self, e):
        res = AuthenticationController.validate_forget_password(
            self.forgot_nik.value,
            self.forgot_mother.value
        )
        if res["ok"]:
            self.change_state("forgot_2")
        else:
            self.show_snack(res["message"], True)

    def handle_forgot_final(self, e):
        res = AuthenticationController.update_password_from_forget_password(
            self.forgot_pass.value,
            self.forgot_confirm.value
        )
        if res["ok"]:
            self.show_snack("Password berhasil diubah.")
            self.change_state("login_citizen")
        else:
            self.show_snack(res["message"], True)

    # --- COMPONENTS ---

    def _build_auth_layout(self, title, subtitle, controls, on_back):
        return ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[
                ft.Column(
                    width=400,
                    spacing=SPACING["lg"],
                    controls=[
                        ft.IconButton(icon=ft.Icons.ARROW_BACK, on_click=on_back),
                        ft.Text(title, style=TEXT_STYLE["t2"], color=PRIMARY[900]),
                        ft.Text(subtitle, style=TEXT_STYLE["p2"], color=NEUTRALS[500]),
                        ft.Column(spacing=SPACING["md"], controls=controls)
                    ]
                )
            ]
        )

    def _build_textfield(self, label, hint, value="", is_password=False):
        return ft.TextField(
            label=label,
            hint_text=hint,
            value=value,
            password=is_password,
            can_reveal_password=is_password,
            text_style=TEXT_STYLE["p2"],
            border_radius=RADIUS["md"],
            bgcolor=NEUTRALS[50],
            color=BASE["black"]
        )

    def _build_button(self, text, bg_color, on_click):
        return ft.ElevatedButton(
            text=text,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=RADIUS["md"]),
                bgcolor=bg_color,
                color=BASE["white"],
                text_style=TEXT_STYLE["btn_lg"],
                padding=PADDING["lg"]
            ),
            width=400,
            on_click=on_click
        )

    def _build_link_text(self, text, link_text, on_click):
        return ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[
                ft.Text(text, style=TEXT_STYLE["p3"]),
                ft.TextButton(link_text, style=ft.ButtonStyle(color=PRIMARY[500]), on_click=on_click)
            ]
        )

    def _build_stepper(self, current, total):
        controls = []
        for i in range(1, total + 1):
            color = PRIMARY[500] if i <= current else NEUTRALS[300]
            controls.append(ft.Icon(ft.Icons.CIRCLE, color=color, size=12))
            if i < total:
                controls.append(ft.Container(width=50, height=2, bgcolor=color))
        return ft.Row(alignment=ft.MainAxisAlignment.CENTER, controls=controls)
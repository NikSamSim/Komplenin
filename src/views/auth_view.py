import flet as ft
import time
import threading
from theme import *
from controllers.authentication_controller import AuthenticationController
from views.components.button_box import ButtonBox
from views.components.field_input import UniversalInputField

class AuthView(ft.Container):
    def __init__(self, page: ft.Page):
        super().__init__()
        self.page = page
        self.expand = True
        self.bgcolor = BASE["white"]
        
        # State Manajemen
        self.current_view = "loading" 
        
        # Data Form
        self.form_data = {
            "name": "", "nik": "", "kk": "", "mother_name": "", 
            "password": "", "confirm_password": "", "govt_id": ""
        }

        # Render awal
        self._refresh_layout()
        
        # Jalankan timer loading
        self._start_loading_timer()

    def _start_loading_timer(self):
        def timer():
            time.sleep(1.5)
            self.change_state("landing")
        threading.Thread(target=timer, daemon=True).start()

    def _refresh_layout(self):
        self.content = ft.Container(
            expand=True,
            padding=0,
            content=self._get_content_by_state()
        )

    def update_view(self):
        self._refresh_layout()
        self.update()

    def change_state(self, new_state):
        if new_state in ["landing", "register_1", "login_citizen", "login_govt"]:
            AuthenticationController.logout()

        # Reset form data saat masuk ke flow registrasi baru
        if new_state == "register_1":
            self.form_data = {k: "" for k in self.form_data}
            
        self.current_view = new_state
        self.update_view()

    def _get_content_by_state(self):
        if self.current_view == "loading":
            return self.loading_page()
        
        content = None
        if self.current_view == "landing":
            content = self.landing_content()
        elif self.current_view == "login_citizen":
            content = self.login_citizen_content()
        elif self.current_view == "login_govt":
            content = self.login_govt_content()
        elif self.current_view.startswith("register"):
            content = self.register_content()
        elif self.current_view.startswith("forgot"):
            content = self.forgot_password_content()
            
        if content:
            return self._build_split_layout(content)
        return ft.Container()
    
    def loading_page(self):
        return ft.Container(
            expand=True,
            bgcolor=BASE["white"],
            content=ft.Image(
                src="assets/logo/Loading Page.png",
                fit=ft.ImageFit.COVER,
                width=float("inf"),
                height=float("inf")
            )
        )

    def _build_split_layout(self, content_widget):
        return ft.Row(
            expand=True,
            spacing=0,
            controls=[
                # KIRI (Form Area)
                ft.Container(
                    expand=5,
                    padding=ft.padding.only(left=60, top=60, right=60, bottom=20), 
                    bgcolor=BASE["white"],
                    content=ft.Column(
                        controls=[
                            ft.Container(
                                content=ft.Image(src="assets/logo/logo-main.png", width=150),
                                alignment=ft.alignment.top_left,
                                padding=ft.padding.only(bottom=20)
                            ),
                            ft.Container(
                                content=content_widget,
                                expand=True,
                                alignment=ft.alignment.center 
                            )
                        ]
                    )
                ),
                ft.Container(
                    expand=3,
                    padding=0,
                    content=ft.Image(
                        src="assets/logo/Auth_view.png",
                        fit=ft.ImageFit.COVER,
                        expand=True,
                    )
                )
            ]
        )
        
    def _build_back_button(self, target_state):
        return ft.Container(
            ink=True,                    
            padding=ft.padding.symmetric(vertical=10, horizontal=4),                            
            on_click=lambda e: self.change_state(target_state),
            content=ft.Row(
                spacing=8,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Icon(ft.Icons.REPLY, color=SECONDARY[500], size=20),
                    ft.Text(
                        "Kembali",
                        color=SECONDARY[500],
                        weight=ft.FontWeight.W_600,
                        size=14
                    )
                ]
            )
        )

    def _build_stepper_ui(self, current):
        steps = [
            {"id": 1, "label": "Masukkan NIK Anda"},
            {"id": 2, "label": "Konfirmasi data diri Anda"},
            {"id": 3, "label": "Buat kata sandi Anda"}
        ]
        
        controls = []
        for step in steps:
            i = step["id"]
            color = SECONDARY[500] if i <= current else NEUTRALS[300]
            
            step_indicator = ft.Column(
                spacing=4,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(
                        width=30, height=30,
                        border_radius=15,
                        bgcolor=color,
                        alignment=ft.alignment.center,
                        content=ft.Text(str(i), color="white", size=12, weight="bold")
                    ),
                    ft.Text(step["label"], size=10, color=color, weight=ft.FontWeight.BOLD)
                ]
            )
            controls.append(step_indicator)
            
            if i < 3:
                controls.append(
                    ft.Container(
                        height=2, width=60, 
                        bgcolor=color if i < current else NEUTRALS[200],
                        margin=ft.margin.only(bottom=15)
                    )
                )
        
        return ft.Row(
            controls=controls,
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.CENTER
        )

    def landing_content(self):
        return ft.Column(
            spacing=24,
            scroll=ft.ScrollMode.AUTO,
            controls=[
                ft.Text("Selamat Datang!", style=TEXT_STYLE["t2"], color=PRIMARY[900]), 
                ft.Text(
                    "Pilih peran Anda untuk mulai berkontribusi dalam mewujudkan lingkungan yang lebih baik.",
                    style=TEXT_STYLE["p2"], color=NEUTRALS[500], width=450
                ),
                ft.Column(
                    spacing=16,
                    controls=[
                        ButtonBox(text="Warga", width=450, radius=RADIUS["md"], on_click=lambda: self.change_state("login_citizen")),
                        ButtonBox(text="Pemerintah", width=450, radius=RADIUS["md"], on_click=lambda: self.change_state("login_govt")),
                        ButtonBox(text="Sebagai Tamu", width=450, radius=RADIUS["md"], on_click=lambda: self.page.go("/beranda")),
                    ]
                )
            ]
        )

    def login_citizen_content(self):
        self.nik_field = UniversalInputField(placeholder="Masukkan NIK Anda", filled=True)
        self.pass_field = UniversalInputField(placeholder="Masukkan Kata Sandi", password=True, can_reveal_password=True, filled=True)

        return ft.Column(
            spacing=16, width=450,
            scroll=ft.ScrollMode.AUTO,
            controls=[
                ft.Text("Masuk", style=TEXT_STYLE["t2"], color=BASE["black"], weight=ft.FontWeight.BOLD),
                ft.Text("Masuk untuk mengakses akun Komplenin Anda", style=TEXT_STYLE["p2"], color=NEUTRALS[500]),
                
                ft.Text("NIK", style=TEXT_STYLE["p4"], weight=FONT_WEIGHT["regular"], color=NEUTRALS[300]),
                self.nik_field,
                
                ft.Text("Kata Sandi", style=TEXT_STYLE["p4"], weight=FONT_WEIGHT["regular"], color=NEUTRALS[300]),
                self.pass_field,

                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.TextButton(content=ft.Text("Lupa Kata Sandi?", style=TEXT_STYLE["p3"], color=ERROR[500], weight=ft.FontWeight.W_600), on_click=lambda e: self.change_state("forgot_1"))
                    ]
                ),
                
                ft.Container(height=10),
                ButtonBox(text="Masuk", width=450, radius=RADIUS["md"], on_click=lambda: self.handle_login_citizen(None)),
                
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        ft.Text("Tidak memiliki akun?", style=TEXT_STYLE["p3"], color=NEUTRALS[500]),
                        ft.TextButton(content=ft.Text("Buat Akun", style=TEXT_STYLE["p3"], color=ERROR[500], weight=ft.FontWeight.BOLD), on_click=lambda e: self.change_state("register_1"))
                    ]
                ),
                self._build_back_button("landing")
            ]
        )

    def login_govt_content(self):
        self.govt_id_field = UniversalInputField(placeholder="Masukkan ID Pemerintah", filled=True)
        self.pass_field = UniversalInputField(placeholder="Masukkan Kata Sandi", password=True, can_reveal_password=True, filled=True)

        return ft.Column(
            spacing=16, width=450,
            scroll=ft.ScrollMode.AUTO, 
            controls=[
                ft.Text("Masuk", style=TEXT_STYLE["t2"], color=BASE["black"], weight=ft.FontWeight.BOLD),
                ft.Text("Masuk untuk mengakses akun Komplenin Anda", style=TEXT_STYLE["p2"], color=NEUTRALS[500]),
                
                ft.Text("ID Pemerintah*", style=TEXT_STYLE["p4"], weight=FONT_WEIGHT["regular"], color=NEUTRALS[300]),
                self.govt_id_field,
                
                ft.Text("Kata Sandi*", style=TEXT_STYLE["p4"], weight=FONT_WEIGHT["regular"], color=NEUTRALS[300]),
                self.pass_field,

                ft.Container(height=10),
                ButtonBox(text="Masuk", width=450, radius=RADIUS["md"], on_click=lambda: self.handle_login_govt(None)),
                self._build_back_button("landing")
            ]
        )
    def register_content(self):
        step = int(self.current_view.split("_")[1])
        controls_list = []
        btn_text = "Lanjut"
        btn_action = None
        back_target = "login_citizen" if step == 1 else f"register_{step-1}"

        if step == 1:
            self.reg_name = UniversalInputField(placeholder="Nama sesuai KTP", value=self.form_data["name"], filled=True)
            self.reg_nik = UniversalInputField(placeholder="Nomor Induk Kependudukan", value=self.form_data["nik"], filled=True)
            controls_list = [
                ft.Text("Nama Lengkap*", style=TEXT_STYLE["p4"], weight=FONT_WEIGHT["regular"], color=NEUTRALS[300]), self.reg_name,
                ft.Text("NIK*", style=TEXT_STYLE["p4"], weight=FONT_WEIGHT["regular"], color=NEUTRALS[300]), self.reg_nik
            ]
            btn_action = lambda: self.handle_register_step_1()
        elif step == 2:
            self.reg_kk = UniversalInputField(placeholder="Nomor Kartu Keluarga", value=self.form_data["kk"], filled=True)
            self.reg_mother = UniversalInputField(placeholder="Sesuai Kartu Keluarga", value=self.form_data["mother_name"], filled=True)
            controls_list = [
                ft.Text("Nomor KK", style=TEXT_STYLE["p4"], weight=FONT_WEIGHT["regular"], color=NEUTRALS[300]), self.reg_kk,
                ft.Text("Nama Ibu Kandung", style=TEXT_STYLE["p4"], weight=FONT_WEIGHT["regular"], color=NEUTRALS[300]), self.reg_mother
            ]
            btn_action = lambda: self.handle_register_step_2_and_validate() 
        elif step == 3:
            self.reg_pass = UniversalInputField(placeholder="Minimal 8 karakter", password=True, can_reveal_password=True, filled=True)
            self.reg_confirm = UniversalInputField(placeholder="Ulangi kata sandi", password=True, can_reveal_password=True, filled=True)
            controls_list = [
                ft.Text("Buat Kata Sandi", style=TEXT_STYLE["p4"], weight=FONT_WEIGHT["regular"], color=NEUTRALS[300]), self.reg_pass,
                ft.Text("Konfirmasi Kata Sandi", style=TEXT_STYLE["p4"], weight=FONT_WEIGHT["regular"], color=NEUTRALS[300]), self.reg_confirm
            ]
            btn_text = "Buat Akun"
            btn_action = lambda: self.handle_register_final()

        return ft.Column(
            spacing=16, width=450,
            scroll=ft.ScrollMode.AUTO, 
            controls=[
                ft.Text("Buat Akun", style=TEXT_STYLE["t2"], color=BASE["black"], weight=ft.FontWeight.BOLD),
                ft.Text("Mari persiapkan akun Anda", style=TEXT_STYLE["p2"], color=NEUTRALS[500]),
                self._build_stepper_ui(step),
                ft.Column(spacing=10, controls=controls_list),
                ft.Container(height=10),
                ButtonBox(text=btn_text, width=450, radius=RADIUS["md"], on_click=btn_action),
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        ft.Text("Sudah punya akun?", style=TEXT_STYLE["p3"], color=NEUTRALS[500]),
                        ft.TextButton(
                            content=ft.Text("Masuk", style=TEXT_STYLE["p3"], color=ERROR[500], weight=ft.FontWeight.BOLD),
                            on_click=lambda e: self.change_state("login_citizen")
                        )
                    ]
                ),
                self._build_back_button(back_target)
            ]
        )

    def forgot_password_content(self):
        step = int(self.current_view.split("_")[1])
        controls_list = []
        btn_text = "Verifikasi"
        btn_action = None
        back_target = "login_citizen"

        if step == 1:
            self.forgot_nik = UniversalInputField(placeholder="Nomor Induk Kependudukan", filled=True)
            self.forgot_mother = UniversalInputField(placeholder="Untuk verifikasi keamanan", filled=True)
            controls_list = [
                ft.Text("NIK", style=TEXT_STYLE["p4"], weight=FONT_WEIGHT["regular"], color=NEUTRALS[300]), self.forgot_nik,
                ft.Text("Nama Ibu Kandung", style=TEXT_STYLE["p4"], weight=FONT_WEIGHT["regular"], color=NEUTRALS[300]), self.forgot_mother
            ]
            btn_action = lambda: self.handle_forgot_validate(None)
        elif step == 2:
            back_target = "forgot_1"
            btn_text = "Ubah Password"
            self.forgot_pass = UniversalInputField(placeholder="Buat sandi baru", password=True, can_reveal_password=True, filled=True)
            self.forgot_confirm = UniversalInputField(placeholder="Ulangi sandi baru", password=True, can_reveal_password=True, filled=True)
            controls_list = [
                ft.Text("Kata Sandi Baru", style=TEXT_STYLE["p4"], weight=FONT_WEIGHT["regular"], color=NEUTRALS[300]), self.forgot_pass,
                ft.Text("Konfirmasi Kata Sandi", style=TEXT_STYLE["p4"], weight=FONT_WEIGHT["regular"], color=NEUTRALS[300]), self.forgot_confirm
            ]
            btn_action = lambda: self.handle_forgot_final(None)

        return ft.Column(
            spacing=16, width=450,
            scroll=ft.ScrollMode.AUTO, 
            controls=[
                ft.Text("Lupa Kata Sandi" if step == 1 else "Ubah Kata Sandi", style=TEXT_STYLE["t2"], color=BASE["black"], weight=ft.FontWeight.BOLD),
                ft.Text("Konfirmasi identitas Anda" if step == 1 else "Buat kata sandi baru", style=TEXT_STYLE["p2"], color=NEUTRALS[500]),
                ft.Container(height=10),
                ft.Column(spacing=10, controls=controls_list),
                ft.Container(height=10),
                ButtonBox(text=btn_text, width=450, radius=RADIUS["md"], on_click=btn_action),
                self._build_back_button(back_target)
            ]
        )

    def show_snack(self, message, is_error=False):
        self.page.snack_bar = ft.SnackBar(
            content=ft.Text(message),
            bgcolor=ERROR[500] if is_error else SUCCESS[500]
        )
        self.page.snack_bar.open = True
        self.page.update()

    def handle_login_citizen(self, e):
        self.nik_field.error_text = ""
        self.pass_field.error_text = ""

        has_error = False
        if not self.nik_field.value:
            self.nik_field.error_text = "NIK wajib diisi"
            has_error = True
        
        if not self.pass_field.value:
            self.pass_field.error_text = "Kata sandi wajib diisi"
            has_error = True
            
        if has_error:
            self.update()
            return
        AuthenticationController.logout()
        res = AuthenticationController.login_as_citizen(self.nik_field.value, self.pass_field.value)
        
        if res["ok"]:
            # Jika Login Sukses
            self._handle_auth_response(res)
        else:
            # Jika Login Gagal
            msg = res["message"]            
            if "belum diaktivasi" in msg:
                self.nik_field.error_text = "Akun Belum Aktif. Silahkan Registrasi"
                self.show_snack(msg, is_error=True)
            elif "NIK atau Kata Sandi Salah" in msg:
                 self.show_snack(msg, is_error=True)
            else:
                self.show_snack(msg, is_error=True)
            
            self.update()

    def handle_login_govt(self, e):
        self.govt_id_field.error_text = ""
        self.pass_field.error_text = ""
        
        has_error = False
        
        if not self.govt_id_field.value:
            self.govt_id_field.error_text = "ID Pemerintah wajib diisi"
            has_error = True
            
        if not self.pass_field.value:
            self.pass_field.error_text = "Kata sandi wajib diisi"
            has_error = True
            
        if has_error:
            self.update()
            return
        AuthenticationController.logout()
        res = AuthenticationController.login_as_government(self.govt_id_field.value, self.pass_field.value)
        self._handle_auth_response(res)

    def _handle_auth_response(self, res):
        if res["ok"]:
            self.show_snack(res["message"])
            self.page.go("/beranda")
        else:
            self.show_snack(res["message"], is_error=True)

    def handle_register_step_1(self):
        self.reg_name.error_text = ""
        self.reg_nik.error_text = ""
        self.form_data["name"] = self.reg_name.value
        self.form_data["nik"] = self.reg_nik.value
        has_error = False

        if not self.form_data["name"]:
            self.reg_name.error_text = "Nama Lengkap wajib diisi"
            has_error = True
            
        if not self.form_data["nik"]:
            self.reg_nik.error_text = "NIK wajib diisi"
            has_error = True
        elif self.form_data["nik"].isdigit():
            self.reg_nik.error_text = "NIK harus 16 digit angka"
            has_error = True
            
        if has_error:
            self.update()
            return
        res = AuthenticationController.check_registration_eligibility(
            name=self.form_data["name"],
            national_id=self.form_data["nik"]
        )
        if res["ok"]:
            self.change_state("register_2")
        else:
            if "sudah terdaftar" in res["message"]:
                 self.reg_nik.error_text = "NIK sudah terdaftar"
                 self.show_snack(res["message"], is_error=True)
            else:
                 self.show_snack(res["message"], is_error=True)
            
            self.update()

    def handle_register_step_2_and_validate(self):
        self.reg_kk.error_text = ""
        self.reg_mother.error_text = ""
        self.form_data["kk"] = self.reg_kk.value
        self.form_data["mother_name"] = self.reg_mother.value
        has_error = False
        if not self.form_data["kk"]:
            self.reg_kk.error_text = "Nomor KK wajib diisi"
            has_error = True
            
        if not self.form_data["mother_name"]:
            self.reg_mother.error_text = "Nama Ibu Kandung wajib diisi"
            has_error = True
            
        if has_error:
            self.update()
            return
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
        self.reg_pass.error_text = ""
        self.reg_confirm.error_text = ""
        
        pass_val = self.reg_pass.value
        confirm_val = self.reg_confirm.value
        
        has_error = False
        
        if not pass_val:
            self.reg_pass.error_text = "Kata sandi wajib diisi"
            has_error = True
        elif len(pass_val) < 8:
            self.reg_pass.error_text = "Minimal 8 karakter"
            has_error = True
            
        if not confirm_val:
            self.reg_confirm.error_text = "Konfirmasi wajib diisi"
            has_error = True
        elif pass_val != confirm_val:
            self.reg_confirm.error_text = "Kata sandi tidak cocok"
            has_error = True
        
        if has_error:
            self.update()
            return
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
        self.forgot_nik.error_text = ""
        self.forgot_mother.error_text = ""
        
        has_error = False
        
        if not self.forgot_nik.value:
            self.forgot_nik.error_text = "NIK wajib diisi"
            has_error = True
            
        if not self.forgot_mother.value:
            self.forgot_mother.error_text = "Nama Ibu Kandung wajib diisi"
            has_error = True
            
        if has_error:
            self.update()
            return
        res = AuthenticationController.validate_forget_password(
            self.forgot_nik.value,
            self.forgot_mother.value
        )
        if res["ok"]:
            self.change_state("forgot_2")
        else:
            self.show_snack(res["message"], True)

    def handle_forgot_final(self, e):
        self.forgot_pass.error_text = ""
        self.forgot_confirm.error_text = ""
        
        pass_val = self.forgot_pass.value
        confirm_val = self.forgot_confirm.value
        
        has_error = False
        
        if not pass_val:
            self.forgot_pass.error_text = "Kata sandi baru wajib diisi"
            has_error = True
        elif len(pass_val) < 8:
            self.forgot_pass.error_text = "Minimal 8 karakter"
            has_error = True
            
        if not confirm_val:
            self.forgot_confirm.error_text = "Konfirmasi wajib diisi"
            has_error = True
        elif pass_val != confirm_val:
            self.forgot_confirm.error_text = "Kata sandi tidak cocok"
            has_error = True
            
        if has_error:
            self.update()
            return
        res = AuthenticationController.update_password_from_forget_password(
            self.forgot_pass.value,
            self.forgot_confirm.value
        )
        if res["ok"]:
            self.show_snack("Password berhasil diubah.")
            self.change_state("login_citizen")
        else:
            self.show_snack(res["message"], True)

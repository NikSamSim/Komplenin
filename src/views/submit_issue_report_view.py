import flet as ft
import os
from theme import SPACING, TEXT_STYLE, NEUTRALS, PRIMARY, RADIUS, PADDING, ERROR, SECONDARY
from controllers.issue_report_controller import IssueReportController
from views.components.header import HeaderProfileOnly
from views.components.popup_confirmation import ConfirmationPopUp

class SubmitIssueReportView(ft.Container):
    MAX_FILE_SIZE_MB = 10
    ALLOWED_EXT = ["jpg", "jpeg", "png"]

    def __init__(self, page: ft.Page):
        super().__init__()
        self.page = page
        self.expand = True
        page.theme_mode = ft.ThemeMode.LIGHT

        self.selected_file_path = None
        self.selected_file_size = 0
        self.is_submitting = False
        self.confirmation_popup = ConfirmationPopUp(page)
        self.popup_dialog = ft.AlertDialog(
            modal=True,
            content_padding=0,
            content=ft.Container(),
        )

        # --- HEADER ---
        self.header = HeaderProfileOnly(page)

        # --- INPUT FIELDS ---
        self.title_input = ft.TextField(
            hint_text="Masukkan judul laporan",
            color=NEUTRALS[900],
            border_radius=RADIUS["sm"],
            filled=True,
            bgcolor="white",
            border_color=NEUTRALS[300]
        )
        self.title_field = ft.Column(
            spacing=4,
            controls=[
                ft.Row([
                    ft.Text("Judul Laporan", style=TEXT_STYLE["p3"], color=NEUTRALS[900]),
                    ft.Text("*", style=TEXT_STYLE["p3"], color=ERROR[500])
                ]),
                self.title_input
            ]
        )

        self.category_input = ft.Dropdown(
            hint_text="Pilih kategori laporan",
            options=[ft.dropdown.Option(k) for k in IssueReportController.issue_report_category_options()],
            color=NEUTRALS[900],
            filled=True,
            fill_color="white",
            bgcolor="white",
            border_color=NEUTRALS[300],
            border_radius=RADIUS["sm"],
            expand=True
        )
        self.category_field = ft.Column(
            spacing=4,
            controls=[
                ft.Row([
                    ft.Text("Kategori", style=TEXT_STYLE["p3"], color=NEUTRALS[900]),
                    ft.Text("*", style=TEXT_STYLE["p3"], color=ERROR[500])
                ]),
                self.category_input
            ]
        )

        self.description_input = ft.TextField(
            hint_text="Masukkan deskripsi laporan",
            color=NEUTRALS[900],
            multiline=True,
            min_lines=6,
            border_radius=RADIUS["sm"],
            filled=True,
            bgcolor="white",
            border_color=NEUTRALS[300]
        )
        self.description_field = ft.Column(
            spacing=4,
            controls=[
                ft.Row([
                    ft.Text("Deskripsi Laporan", style=TEXT_STYLE["p3"], color=NEUTRALS[900]),
                    ft.Text("*", style=TEXT_STYLE["p3"], color=ERROR[500])
                ]),
                self.description_input
            ]
        )

        self.location_input = ft.TextField(
            hint_text="Masukkan lokasi masalah",
            color=NEUTRALS[900],
            border_radius=RADIUS["sm"],
            filled=True,
            bgcolor="white",
            border_color=NEUTRALS[300]
        )
        self.location_field = ft.Column(
            spacing=4,
            controls=[
                ft.Row([
                    ft.Text("Lokasi Masalah", style=TEXT_STYLE["p3"], color=NEUTRALS[900]),
                    ft.Text("*", style=TEXT_STYLE["p3"], color=ERROR[500])
                ]),
                self.location_input
            ]
        )

        # --- FILE PICKER ---
        self.file_picker = ft.FilePicker(on_result=self._on_file_picker_result)

        self.upload_inner_content = ft.Container(
            content=self._build_upload_placeholder(),
            expand=True,
            alignment=ft.alignment.center
        )
        self.upload_box = ft.GestureDetector(
            on_tap=lambda e: self.file_picker.pick_files(allow_multiple=False),
            mouse_cursor=ft.MouseCursor.CLICK,
            content=ft.Container(
                content=self.upload_inner_content,
                padding=20,
                border=ft.border.all(2, NEUTRALS[300]),
                border_radius=RADIUS["sm"],
                bgcolor="white",
                width=420,
                height=240
            )
        )

        # --- SUBMIT BUTTON ---
        self.submit_btn = ft.ElevatedButton(
            "Kirim",
            icon=ft.Icons.SEND,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=RADIUS["sm"]),
                color="#FFFFFF",
                bgcolor=SECONDARY[500],
                padding=15
            ),
            on_click=self._on_submit,
            width=140,
            height=48
        )

        # --- MAIN LAYOUT ---
        self.content = ft.Container(
            padding=0,
            expand=True,
            content=ft.Column(
                scroll="auto",
                spacing=SPACING["lg"],
                expand=True,
                controls=[
                    self.header,
                    ft.Text("Laporkan Masalah", style=TEXT_STYLE["t2"], color=NEUTRALS[900]),
                    ft.Text(
                        "Menemukan masalah di sekitar Anda? Isi formulir ini agar dapat segera ditindaklanjuti.",
                        style=TEXT_STYLE["p2"],
                        color=NEUTRALS[700]
                    ),
                    ft.Row(
                        expand=True,  
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        vertical_alignment=ft.CrossAxisAlignment.STRETCH, 
                        controls=[
                            ft.Container(
                                expand=True,
                                content=ft.Card(
                                    elevation=0,
                                    content=ft.Container(
                                        padding=PADDING["xl"],
                                        bgcolor=NEUTRALS[50],
                                        border_radius=RADIUS["md"],
                                        expand=True,
                                        content=ft.Column(
                                            spacing=20,
                                            expand=True, 
                                            scroll=ft.ScrollMode.AUTO, 
                                            controls=[
                                                ft.Text("Informasi Umum", style=TEXT_STYLE["t5"], color=NEUTRALS[900]),
                                                ft.Text(
                                                    "Masukkan informasi laporan Anda sesuai kolom di bawah ini",
                                                    style=TEXT_STYLE["p3"],
                                                    color=NEUTRALS[700]
                                                ),
                                                self.title_field,
                                                self.category_field,
                                                self.description_field,
                                                self.location_field
                                            ]
                                        )
                                    )
                                )
                            ),
                            ft.Container(width=30),
                            ft.Column(
                                controls=[
                                    ft.Container(
                                        width=460,
                                        content=ft.Card(
                                            elevation=0,
                                            content=ft.Container(
                                                padding=PADDING["xl"],
                                                bgcolor=NEUTRALS[50],
                                                border_radius=RADIUS["md"],
                                                content=ft.Column(
                                                    spacing=16,
                                                    controls=[
                                                        ft.Text("Unggah Media", style=TEXT_STYLE["t5"], color=NEUTRALS[900]),
                                                        ft.Text("Tambahkan bukti laporan Anda di sini", style=TEXT_STYLE["p3"], color=NEUTRALS[700]),
                                                        self.upload_box,
                                                        ft.Text(
                                                            "Hanya mendukung file .jpg dan .png (maksimal 10 MB)",
                                                            style=TEXT_STYLE["p4"],
                                                            color=NEUTRALS[600]
                                                        ),
                                                        ft.Row(
                                                            alignment=ft.MainAxisAlignment.END,
                                                            controls=[self.submit_btn]
                                                        )
                                                    ]
                                                )
                                            )
                                        )
                                    )
                                ]
                            )
                        ]
                    )
                ]
            )
        )

        self.content_container = ft.Container(
            expand=True,
            padding=ft.padding.only(top=-6),
            content=self.content
        )

        try:
            self.page.overlay.append(self.file_picker)
        except:
            pass

        try:
            if self.popup_dialog not in self.page.overlay:
                self.page.overlay.append(self.popup_dialog)
        except Exception:
            pass

    # --- PLACEHOLDER UPLOAD ---
    def _build_upload_placeholder(self):
        if not self.selected_file_path:
            return ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Icon(ft.Icons.CLOUD_UPLOAD, size=48, color=PRIMARY[400]),
                    ft.Text("Seret file Anda atau", style=TEXT_STYLE["p3"], color=NEUTRALS[700]),
                    ft.Text("Telusuri", style=TEXT_STYLE["p3"], color=SECONDARY[500]),
                    ft.Text("File maksimal 10 MB, hanya JPG/PNG", style=TEXT_STYLE["p4"], color=NEUTRALS[600])
                ]
            )
        else:
            name = os.path.basename(self.selected_file_path)
            size_kb = int(self.selected_file_size / 1024)
            return ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Column(
                        spacing=2,
                        controls=[
                            ft.Text(name, style=TEXT_STYLE["p2"]),
                            ft.Text(f"{size_kb} KB", style=TEXT_STYLE["p4"])
                        ]
                    ),
                    ft.IconButton(ft.Icons.CLOSE, icon_color=ERROR[500], on_click=self._on_remove_file)
                ]
            )

    # --- FILE PICKER RESULT ---
    def _on_file_picker_result(self, e):
        try:
            if not e.files:
                return
            picked = e.files[0]
            path = getattr(picked, "path", None) or picked.name
            ext = path.split(".")[-1].lower()
            if ext not in self.ALLOWED_EXT:
                self._show_failure_popup("Format file harus JPG atau PNG")
                return
            size = os.path.getsize(path)
            if size > self.MAX_FILE_SIZE_MB * 1024 * 1024:
                self._show_failure_popup("Ukuran file tidak boleh lebih dari 10 MB")
                return
            self.selected_file_path = path
            self.selected_file_size = size
            self.upload_inner_content.content = self._build_upload_placeholder()
            self.update()
        except Exception as ex:
            self._show_failure_popup(f"Gagal memilih file: {ex}")

    # --- REMOVE FILE ---
    def _on_remove_file(self, e=None):
        self.selected_file_path = None
        self.upload_inner_content.content = self._build_upload_placeholder()
        self.update()

    # --- VALIDATE FORM ---
    def _validate_form(self):
        if not self.title_input.value.strip():
            return False, "Judul laporan harus diisi"
        if not self.category_input.value:
            return False, "Kategori harus dipilih"
        if not self.description_input.value.strip():
            return False, "Deskripsi laporan harus diisi"
        if not self.location_input.value.strip():
            return False, "Lokasi masalah harus diisi"
        if not self.selected_file_path:
            return False, "Silakan unggah bukti laporan"
        return True, None

    # --- SUBMIT FORM ---
    def _on_submit(self, e):
        print("Submitting issue report...")
        if self.is_submitting:
            return
        ok, msg = self._validate_form()
        if not ok:
            self._show_failure_popup(msg, title="Form Tidak Lengkap")
            return
        self.is_submitting = True
        self.submit_btn.disabled = True
        self.submit_btn.text = "Mengirim..."
        self.update()
        try:
            res = IssueReportController.create_issue_report(
                self.title_input.value,
                self.category_input.value,
                self.description_input.value,
                self.location_input.value,
                self.selected_file_path
            )
            if isinstance(res, dict) and res.get("ok"):
                print("Issue report submitted successfully")
                self._show_success_popup()
                self.title_input.value = ""
                self.category_input.value = None
                self.description_input.value = ""
                self.location_input.value = ""
                self._on_remove_file()
            else:
                print("Failed to submit issue report:", res)
                self._show_failure_popup(res.get("message", "Gagal mengirim laporan"), title="Laporan Gagal Terkirim")
        except Exception as ex:
            print("Error submitting issue report:", ex)
            self._show_failure_popup(f"Gagal mengirim laporan: {ex}", title="Laporan Gagal Terkirim")
        self.is_submitting = False
        self.submit_btn.disabled = False
        self.submit_btn.text = "Kirim"
        self.update()

    def _close_dialog(self):
        dialog = getattr(self, "popup_dialog", None)
        if dialog and getattr(dialog, "open", False):
            dialog.open = False
            self.page.update()

    def _open_dialog(self, content):
        dialog = getattr(self, "popup_dialog", None)
        if not dialog:
            return
        dialog.content = content
        dialog.open = True
        self.page.update()

    def _show_success_popup(self, message="Laporan telah diunggah dan dapat diakses oleh publik"):
        """Show success confirmation popup after successful submit."""
        def _on_confirm(e=None):
            self._close_dialog()

        content = self.confirmation_popup.berhasil_unggah_popup(
            _on_confirm,
            message=message,
        )
        self._open_dialog(content)

    def _show_failure_popup(self, message, title="Laporan Gagal Diunggah"):
        """Display gagal unggah popup variant with custom text."""
        def _on_confirm(e=None):
            self._close_dialog()

        content = self.confirmation_popup.gagal_unggah_popup(
            _on_confirm,
            title=title,
            message=message,
        )
        self._open_dialog(content)

    # --- BUILD ---
    def build(self):
        return self.content_container

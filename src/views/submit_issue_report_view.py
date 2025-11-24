import flet as ft
import os
from pathlib import Path
from typing import Optional

from theme import SPACING, TEXT_STYLE, NEUTRALS, PRIMARY, RADIUS, PADDING, ERROR
from controllers.issue_report_controller import IssueReportController


class SubmitIssueReportView(ft.Container):
    MAX_FILE_SIZE_MB = 10
    ALLOWED_EXT = ["jpg", "jpeg", "png"]

    def __init__(self, page: ft.Page):
        super().__init__()
        self.page = page
        self.expand = True
        page.theme_mode = ft.ThemeMode.LIGHT

        self.selected_file_path: Optional[str] = None
        self.selected_file_size = 0
        self.is_submitting = False

        # =================================
        # INPUT FIELD DEFINITIONS (FIXED)
        # =================================

        # JUDUL
        self.title_input = ft.TextField(
            hint_text="Masukkan judul laporan",
            color=NEUTRALS[900],
            border_radius=RADIUS["sm"],
            filled=True,
            bgcolor=NEUTRALS[50],
            border_color=NEUTRALS[300],
        )
        self.title_field = ft.Column(
            spacing=4,
            controls=[
                ft.Row([
                    ft.Text("Judul Laporan", style=TEXT_STYLE["p3"], color=NEUTRALS[900]),
                    ft.Text("*", style=TEXT_STYLE["p3"], color=ERROR[500]),
                ]),
                self.title_input
            ]
        )

        # KATEGORI
        self.category_input = ft.Dropdown(
            hint_text="Pilih kategori laporan",
            options=[ft.dropdown.Option(k) for k in IssueReportController.issue_report_category_options()],
            color=NEUTRALS[900],
            filled=True,
            bgcolor=NEUTRALS[50],
            border_color=NEUTRALS[300],
            border_radius=RADIUS["sm"],
            expand=True,
        )
        self.category_field = ft.Column(
            spacing=4,
            controls=[
                ft.Row([
                    ft.Text("Kategori", style=TEXT_STYLE["p3"], color=NEUTRALS[900]),
                    ft.Text("*", style=TEXT_STYLE["p3"], color=ERROR[500]),
                ]),
                self.category_input
            ]
        )

        # DESKRIPSI
        self.description_input = ft.TextField(
            hint_text="Masukkan deskripsi laporan",
            color=NEUTRALS[900],
            multiline=True,
            min_lines=6,
            border_radius=RADIUS["sm"],
            filled=True,
            bgcolor=NEUTRALS[50],
            border_color=NEUTRALS[300],
        )
        self.description_field = ft.Column(
            spacing=4,
            controls=[
                ft.Row([
                    ft.Text("Deskripsi Laporan", style=TEXT_STYLE["p3"], color=NEUTRALS[900]),
                    ft.Text("*", style=TEXT_STYLE["p3"], color=ERROR[500]),
                ]),
                self.description_input
            ]
        )

        # LOKASI
        self.location_input = ft.TextField(
            hint_text="Masukkan lokasi masalah",
            color=NEUTRALS[900],
            border_radius=RADIUS["sm"],
            filled=True,
            bgcolor=NEUTRALS[50],
            border_color=NEUTRALS[300],
        )
        self.location_field = ft.Column(
            spacing=4,
            controls=[
                ft.Row([
                    ft.Text("Lokasi Masalah", style=TEXT_STYLE["p3"], color=NEUTRALS[900]),
                    ft.Text("*", style=TEXT_STYLE["p3"], color=ERROR[500]),
                ]),
                self.location_input
            ]
        )

        # FILE PICKER
        self.file_picker = ft.FilePicker(on_result=self._on_file_picker_result)

        self.upload_inner_content = ft.Container(
            content=self._build_upload_placeholder(),
            expand=True,
            alignment=ft.alignment.center,
        )

        self.upload_box = ft.GestureDetector(
            on_tap=lambda e: self.file_picker.pick_files(allow_multiple=False),
            mouse_cursor=ft.MouseCursor.CLICK,
            content=ft.Container(
                content=self.upload_inner_content,
                padding=20,
                border=ft.border.all(2, NEUTRALS[300]),
                border_radius=RADIUS["sm"],
                bgcolor=NEUTRALS[50],
                width=420,
                height=240,
            )
        )

        # SUBMIT BUTTON
        self.submit_btn = ft.ElevatedButton(
            "Kirim",
            icon=ft.Icons.SEND,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=RADIUS["sm"]),
                color="#FFFFFF",
                bgcolor=PRIMARY[500],
                padding=15,
            ),
            on_click=self._on_submit,
            width=140,
            height=48,
        )

        # MAIN PAGE LAYOUT
        self.content = ft.Container(
            padding=ft.padding.symmetric(horizontal=20, vertical=40),
            expand=True,
            content=ft.Column(
                spacing=SPACING["lg"],
                expand=True,
                controls=[
                    ft.Text("Laporkan Masalah", style=TEXT_STYLE["t2"], color=NEUTRALS[900]),
                    ft.Text(
                        "Menemukan masalah di sekitar Anda? Isi formulir ini agar dapat segera ditindaklanjuti.",
                        style=TEXT_STYLE["p2"],
                        color=NEUTRALS[700],
                    ),

                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        vertical_alignment=ft.CrossAxisAlignment.START,
                        controls=[
                            ft.Container(
                                expand=True,
                                content=ft.Card(
                                    elevation=0,
                                    content=ft.Container(
                                        padding=PADDING["xl"],
                                        bgcolor=NEUTRALS[100],
                                        border_radius=RADIUS["md"],
                                        content=ft.Column(
                                            spacing=20,
                                            controls=[
                                                ft.Text("Informasi Umum", style=TEXT_STYLE["t5"], color=NEUTRALS[900]),
                                                ft.Text(
                                                    "Masukkan informasi laporan Anda sesuai kolom di bawah ini",
                                                    style=TEXT_STYLE["p3"],
                                                    color=NEUTRALS[700],
                                                ),
                                                self.title_field,
                                                self.category_field,
                                                self.description_field,
                                                self.location_field,
                                            ],
                                        ),
                                    ),
                                ),
                            ),

                            ft.Container(width=30),

                            ft.Container(
                                width=460,
                                content=ft.Card(
                                    elevation=0,
                                    content=ft.Container(
                                        padding=PADDING["xl"],
                                        bgcolor=NEUTRALS[100],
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
                                                    color=NEUTRALS[600],
                                                ),
                                                ft.Row(
                                                    alignment=ft.MainAxisAlignment.END,
                                                    controls=[self.submit_btn],
                                                ),
                                            ],
                                        ),
                                    ),
                                ),
                            ),
                        ],
                    ),
                ],
            ),
        )

        self.content_container = ft.Container(expand=True, content=self.content)

        try:
            self.page.overlay.append(self.file_picker)
        except:
            pass

    # FILE PLACEHOLDER ===============
    def _build_upload_placeholder(self):
        if not self.selected_file_path:
            return ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Icon(ft.Icons.CLOUD_UPLOAD, size=48, color=PRIMARY[400]),
                    ft.Text("Seret file Anda atau", style=TEXT_STYLE["p3"], color=NEUTRALS[700]),
                    ft.Text("Telusuri", style=TEXT_STYLE["p3"], color=PRIMARY[500]),
                    ft.Text("File maksimal 10 MB, hanya JPG/PNG", style=TEXT_STYLE["p4"], color=NEUTRALS[600]),
                ],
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
                            ft.Text(f"{size_kb} KB", style=TEXT_STYLE["p4"]),
                        ],
                    ),
                    ft.IconButton(
                        ft.Icons.CLOSE,
                        icon_color=ERROR[500],
                        on_click=self._on_remove_file
                    ),
                ],
            )

    # FILE PICKER ====================
    def _on_file_picker_result(self, e: ft.FilePickerResultEvent):
        try:
            if not e.files:
                return

            picked = e.files[0]
            path = getattr(picked, "path", None) or picked.name

            # Validate extension
            ext = path.split(".")[-1].lower()
            if ext not in self.ALLOWED_EXT:
                self._show_snack("Format file harus JPG atau PNG", negative=True)
                return

            # Validate size
            size = os.path.getsize(path)
            if size > self.MAX_FILE_SIZE_MB * 1024 * 1024:
                self._show_snack("Ukuran file tidak boleh lebih dari 10 MB", negative=True)
                return

            self.selected_file_path = path
            self.selected_file_size = size
            self.upload_inner_content.content = self._build_upload_placeholder()
            self.update()

        except Exception as ex:
            self._show_snack(f"Gagal memilih file: {ex}", negative=True)

    def _on_remove_file(self, e=None):
        self.selected_file_path = None
        self.upload_inner_content.content = self._build_upload_placeholder()
        self.update()

    # VALIDATION ======================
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

    # SUBMIT ==========================
    def _on_submit(self, e):
        if self.is_submitting:
            return

        ok, msg = self._validate_form()
        if not ok:
            self._show_snack(msg, negative=True)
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
                self.selected_file_path,
            )

            if isinstance(res, dict) and res.get("ok"):
                self._show_snack("Laporan berhasil dikirim")
                self.title_input.value = ""
                self.category_input.value = None
                self.description_input.value = ""
                self.location_input.value = ""
                self._on_remove_file()
            else:
                self._show_snack(res.get("message", "Gagal mengirim laporan"), negative=True)

        except Exception as ex:
            self._show_snack(f"Gagal mengirim laporan: {ex}", negative=True)

        self.is_submitting = False
        self.submit_btn.disabled = False
        self.submit_btn.text = "Kirim"
        self.update()

    # SNACKBAR
    def _show_snack(self, msg: str, negative: bool = False):
        bgcolor = ERROR[100] if negative else NEUTRALS[800]
        self.page.snack_bar = ft.SnackBar(ft.Text(msg), bgcolor=bgcolor)
        self.page.snack_bar.open = True
        self.page.update()

    def build(self):
        return self.content_container

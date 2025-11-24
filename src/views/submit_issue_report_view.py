import flet as ft
import os
from pathlib import Path
from typing import Optional

from theme import SPACING, TEXT_STYLE, NEUTRALS, PADDING
from controllers.issue_report_controller import IssueReportController


class SubmitIssueReportView(ft.Container):
    def __init__(self, page: ft.Page):
        super().__init__()
        self.page = page
        self.expand = True

        self.selected_file_path: Optional[str] = None
        self.is_submitting = False

        self.title_field = ft.TextField(
            label="Judul Laporan*",
            hint_text="Masukkan judul laporan",
            expand=True,
            border_radius=8,
        )

        self.category_options = IssueReportController.issue_report_category_options()
        self.category_dd = ft.Dropdown(
            label="Kategori*",
            hint_text="Pilih kategori laporan",
            options=[ft.dropdown.Option(k) for k in self.category_options],
            width=400,
            border_radius=8,
        )

        self.description_field = ft.TextField(
            label="Deskripsi Laporan*",
            hint_text="Masukkan deskripsi laporan",
            multiline=True,
            min_lines=6,
            border_radius=8,
        )

        self.location_field = ft.TextField(
            label="Lokasi Masalah*",
            hint_text="Masukkan lokasi masalah",
            border_radius=8,
        )

        self.file_picker = ft.FilePicker(on_result=self._on_file_picker_result)
        self.upload_box = ft.Container(
            content=self._build_upload_placeholder(),
            padding=ft.padding.all(18),
            border=ft.border.all(1, NEUTRALS[300]),
            border_radius=8,
            bgcolor=NEUTRALS[50],
            width=420,
            height=240,
        )

        self.submit_btn = ft.ElevatedButton(
            "Kirim",
            icon=ft.Icons.SEND,
            on_click=self._on_submit,
            width=140,
            height=48,
        )

        self.content = ft.Column(
            expand=True,
            spacing=SPACING["lg"],
            controls=[
                ft.Row(
                    controls=[
                        ft.Column(
                            expand=True,
                            spacing=12,
                            controls=[
                                ft.Text("Laporkan Masalah", style=TEXT_STYLE["t3"]),
                                ft.Text(
                                    "Menemukan masalah di sekitar Anda? Isi formulir ini agar dapat segera ditindaklanjuti.",
                                    style=TEXT_STYLE["p2"],
                                ),
                                ft.Container(height=8),

                                ft.Row(
                                    controls=[
                                        ft.Column(
                                            expand=True,
                                            controls=[
                                                ft.Card(
                                                    content=ft.Container(
                                                        padding=18,
                                                        content=ft.Column(
                                                            spacing=16,
                                                            controls=[
                                                                ft.Text("Informasi Umum", style=TEXT_STYLE["t5"]),
                                                                self.title_field,
                                                                self.category_dd,
                                                                self.description_field,
                                                                self.location_field,
                                                            ],
                                                        ),
                                                    )
                                                )
                                            ],
                                        ),

                                        ft.Column(
                                            width=460,
                                            controls=[
                                                ft.Card(
                                                    content=ft.Container(
                                                        padding=18,
                                                        content=ft.Column(
                                                            spacing=12,
                                                            controls=[
                                                                ft.Text("Unggah Media", style=TEXT_STYLE["t5"]),
                                                                ft.Text(
                                                                    "Tambahkan bukti laporan Anda di sini",
                                                                    style=TEXT_STYLE["p3"],
                                                                ),
                                                                self.upload_box,
                                                                ft.Text(
                                                                    "Hanya mendukung file .jpg, .png, .svg, dan .zip",
                                                                    style=TEXT_STYLE["p4"],
                                                                ),
                                                                ft.Row(
                                                                    alignment=ft.MainAxisAlignment.END,
                                                                    controls=[self.submit_btn],
                                                                ),
                                                            ],
                                                        ),
                                                    )
                                                )
                                            ],
                                        ),
                                    ],
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                ),
                            ],
                        )
                    ]
                )
            ],
        )

        self.content_container = ft.Container(expand=True, content=self.content)

        try:
            self.page.overlay.append(self.file_picker)
        except:
            try:
                self.page.overlay.add(self.file_picker)
            except:
                pass

    # handling file
    def _build_upload_placeholder(self):
        if not self.selected_file_path:
            return ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                controls=[
                    ft.Icon(ft.Icons.UPLOAD_FILE, size=48),
                    ft.TextButton(
                        "Pilih file", on_click=lambda e: self.file_picker.pick_files()
                    ),
                ],
            )
        else:
            name = os.path.basename(self.selected_file_path)
            size_kb = int(os.path.getsize(self.selected_file_path) / 1024)

            return ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Column(
                        controls=[
                            ft.Text(name, style=TEXT_STYLE["p2"]),
                            ft.Text(f"{size_kb} KB", style=TEXT_STYLE["p4"]),
                        ]
                    ),
                    ft.IconButton(ft.Icons.CLOSE, on_click=self._on_remove_file),
                ],
            )

    def _on_file_picker_result(self, e: ft.FilePickerResultEvent):
        try:
            if not e.files:
                return
            picked = e.files[0]
            path = getattr(picked, "path", None) or picked.name
            self.selected_file_path = path
            self.upload_box.content = self._build_upload_placeholder()
            self.update()
        except Exception as ex:
            self._show_snack(f"Gagal memilih file: {ex}", negative=True)

    def _on_remove_file(self, e=None):
        self.selected_file_path = None
        self.upload_box.content = self._build_upload_placeholder()
        self.update()

    # validasi
    def _validate_form(self):
        if not self.title_field.value.strip():
            return False, "Judul laporan harus diisi"
        if not self.category_dd.value:
            return False, "Kategori harus dipilih"
        if not self.description_field.value.strip():
            return False, "Deskripsi laporan harus diisi"
        if not self.location_field.value.strip():
            return False, "Lokasi masalah harus diisi"
        if not self.selected_file_path:
            return False, "Silakan unggah bukti laporan"
        return True, None

    # submisi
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
                self.title_field.value,
                self.category_dd.value,
                self.description_field.value,
                self.location_field.value,
                self.selected_file_path,
            )

            if isinstance(res, dict) and res.get("ok"):
                self._show_snack("Laporan berhasil dikirim", negative=False)
                self.title_field.value = ""
                self.category_dd.value = None
                self.description_field.value = ""
                self.location_field.value = ""
                self.selected_file_path = None
                self.upload_box.content = self._build_upload_placeholder()
            else:
                self._show_snack(res.get("message", "Gagal mengirim laporan"), negative=True)
        except Exception as ex:
            self._show_snack(f"Gagal mengirim laporan: {ex}", negative=True)

        self.is_submitting = False
        self.submit_btn.disabled = False
        self.submit_btn.text = "Kirim"
        self.update()

    # UI
    def _show_snack(self, msg: str, negative: bool = False):
        color = NEUTRALS[900] if not negative else "#FCE8E6"
        self.page.snack_bar = ft.SnackBar(ft.Text(msg), bgcolor=color)
        self.page.snack_bar.open = True
        self.page.update()

    def build(self):
        return self.content_container
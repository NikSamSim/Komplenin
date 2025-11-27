from turtle import heading
import flet as ft
from theme import RADIUS, TEXT_STYLE, NEUTRALS, PRIMARY, SECONDARY, ERROR, SUCCESS
from .button_box_custom import ButtonBox


class ConfirmationPopUp:
    def __init__(self, page):
        self.page = page

    # ============================================================
    # 1. GENERAL POPUP
    # ============================================================
    def general_popup(self, title, message, on_confirm):

        return ft.Container(
            width=420,
            height=290,
            padding=24,
            border_radius=RADIUS["lg"],
            bgcolor="white",
            content=ft.Column(
                spacing=20,
                controls=[
                    ft.Container(
                        width=56,
                        height=56,
                        border_radius=999,
                        bgcolor=PRIMARY[50],
                        alignment=ft.alignment.center,
                        content=ft.Icon(ft.Icons.INFO_OUTLINE, size=28, color=PRIMARY[600]),
                    ),

                    ft.Text(title, style=TEXT_STYLE["t4"], color= NEUTRALS[800]),
                    ft.Text(message, style=TEXT_STYLE["p2"], color=NEUTRALS[500]),

                    ft.Row(
                        alignment=ft.MainAxisAlignment.END,
                        controls=[
                            ButtonBox(text="Konfirmasi", on_click=on_confirm)
                        ],
                    )
                ]
            )
        )


    # ============================================================
    # 2. POPUP GAGAL UNGGAH
    # ============================================================
    def gagal_unggah_popup(self, on_confirm, title="Laporan Gagal Diunggah", message="Maaf, laporan gagal diunggah. Silakan coba lagi."):
        return ft.Container(
            width=420,
            height=290,
            padding=24,
            border_radius=RADIUS["lg"],
            bgcolor="white",
            content=ft.Column(
                spacing=20,
                controls=[

                    ft.Container(
                        width=56,
                        height=56,
                        border_radius=999,
                        bgcolor=ERROR[100],
                        alignment=ft.alignment.center,
                        content=ft.Icon(ft.Icons.ERROR_ROUNDED, size=28, color=ERROR[600]),
                    ),

                    ft.Text(title, style=TEXT_STYLE["t4"], color= NEUTRALS[800]),
                    ft.Text(message,
                            style=TEXT_STYLE["p2"], color=NEUTRALS[500]),

                    ft.Row(
                        alignment=ft.MainAxisAlignment.END,
                        controls=[
                            ButtonBox(text="Konfirmasi",
                                      bgcolor=ERROR[600],
                                      on_click=on_confirm)
                        ],
                    )
                ]
            )
        )


    # ============================================================
    # 3. POPUP BERHASIL UNGGAH
    # ============================================================
    def berhasil_unggah_popup(self, on_confirm, title="Laporan Berhasil Diunggah", message="Laporan telah diunggah dan dapat diakses oleh publik"):
        return ft.Container(
            width=420,
            height=290,
            padding=24,
            border_radius=RADIUS["lg"],
            bgcolor="white",
            content=ft.Column(
                spacing=20,
                controls=[

                    ft.Container(
                        width=56,
                        height=56,
                        border_radius=999,
                        bgcolor="#DCFCE7",
                        alignment=ft.alignment.center,
                        content=ft.Icon(ft.Icons.CHECK_CIRCLE_ROUNDED, size=28, color="#16A34A"),
                    ),

                    ft.Text(title, style=TEXT_STYLE["t4"], color= NEUTRALS[800]),
                    ft.Text(
                        message,
                        style=TEXT_STYLE["p2"],
                        color=NEUTRALS[500]
                    ),

                    ft.Row(
                        alignment=ft.MainAxisAlignment.END,
                        controls=[
                            ButtonBox(text="Konfirmasi", on_click=on_confirm, bgcolor=SUCCESS[500])
                        ],
                    )
                ]
            )
        )


    # ============================================================
    # 4. POPUP DELETE 
    # ============================================================
    def delete_popup(self, on_cancel, on_confirm):
        return ft.Container(
            width=420,
            height=290,
            padding=24,
            border_radius=RADIUS["lg"],
            bgcolor="white",
            content=ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=20,
                controls=[

                    ft.Container(
                        width=56,
                        height=56,
                        border_radius=999,
                        bgcolor=ERROR[100],
                        alignment=ft.alignment.center,
                        content=ft.Icon(ft.Icons.DELETE_ROUNDED, size=28, color=ERROR[600]),
                    ),

                    ft.Text("Menghapus laporan", style=TEXT_STYLE["t4"], color= NEUTRALS[800]),

                    ft.Text(
                        "Apakah Anda ingin menghapus unggahan ini?\nTindakan ini tidak dapat dibatalkan.",
                        style=TEXT_STYLE["p2"],
                        color=NEUTRALS[500],
                        text_align=ft.TextAlign.RIGHT
                    ),

                    ft.Row(
                        alignment=ft.MainAxisAlignment.END,
                        spacing=12,
                        controls=[
                            ButtonBox(
                                text="Batalkan",
                                bgcolor="transparent",
                                text_color=ERROR[600],
                                border_color=ERROR[600],
                                on_click=on_cancel
                            ),
                            ButtonBox(
                                text="Hapus",
                                bgcolor=ERROR[600],
                                on_click=on_confirm
                            ),
                        ]
                    )
                ]
            )
        )

import flet as ft
from theme import RADIUS, TEXT_STYLE, NEUTRALS


def build_delete_popup_content(on_cancel, on_confirm):
    """
    Build the delete confirmation content as a Container.

    This is meant to be plugged into the existing global detail AlertDialog:

        detail_dialog = get_detail_dialog(page)
        detail_dialog.content = build_delete_popup_content(on_cancel, on_confirm)
        detail_dialog.open = True
        page.update()
    """

    return ft.Container(
        width=420,
        padding=ft.padding.all(24),
        border_radius=RADIUS["lg"],
        height=290,
        bgcolor="white",
        content=ft.Column(
            spacing=20,
            controls=[
                ft.Row(
                    spacing=12,
                    controls=[
                        ft.Container(
                            width=56,
                            height=56,
                            border_radius=999,
                            bgcolor="#FEE2E2",
                            alignment=ft.alignment.center,
                            content=ft.Icon(
                                ft.Icons.DELETE_ROUNDED,
                                size=28,
                                color="#DC2626",
                            ),
                        ),
                    ],
                ),
                ft.Text("Menghapus laporan", style=TEXT_STYLE["t4"], color=NEUTRALS[900]),
                ft.Text(
                    "Apakah Anda ingin menghapus unggahan ini?\nTindakan ini tidak dapat dibatalkan",
                    style=TEXT_STYLE["p2"],
                    color=NEUTRALS[600],
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.END,
                    spacing=16,
                    controls=[
                        ft.FilledButton(
                            "Batalkan",
                            bgcolor="#FEF2F2",
                            color="#DC2626",
                            on_click=on_cancel,
                        ),
                        ft.FilledButton(
                            "Hapus",
                            bgcolor="#DC2626",
                            color="white",
                            on_click=on_confirm,
                        ),
                    ],
                ),
            ],
        ),
    )

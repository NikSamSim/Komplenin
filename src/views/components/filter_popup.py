import flet as ft
from theme import *

# Filter popup component (matches the provided UI mockup). This is a self-contained
# AlertDialog that can be shown from any view by calling `page.dialog = FilterPopup()`
# then `page.dialog.open = True; page.update()`.

def FilterPopup(on_apply=None, on_clear=None):
    # Build checkboxes and keep references to collect selections
    # Status checkboxes
    status_checks = [
        ft.Checkbox(label="Diterima"),
        ft.Checkbox(label="Sedang diverifikasi"),
        ft.Checkbox(label="Terverifikasi tidak valid"),
        ft.Checkbox(label="Diteruskan ke dinas terkait"),
        ft.Checkbox(label="Dalam Pengerjaan"),
        ft.Checkbox(label="Otomatis ditutup"),
        ft.Checkbox(label="Solusi memuaskan"),
        ft.Checkbox(label="Solusi tidak memuaskan"),
    ]

    # Category checkboxes
    category_checks = [
        ft.Checkbox(label="Fasilitas Umum"),
        ft.Checkbox(label="Transportasi"),
        ft.Checkbox(label="Lalu Lintas"),
        ft.Checkbox(label="Administrasi"),
        ft.Checkbox(label="Lingkungan"),
        ft.Checkbox(label="Lainnya"),
    ]

    # Time checkboxes
    time_checks = [
        ft.Checkbox(label="Hari Ini"),
        ft.Checkbox(label="Minggu ini"),
        ft.Checkbox(label="Bulan ini"),
        ft.Checkbox(label="Tahun Ini"),
    ]

    # Layout rows grouping
    status_cols = ft.Row(spacing=24, controls=[
        ft.Column(spacing=8, controls=status_checks[0:3]),
        ft.Column(spacing=8, controls=status_checks[3:6]),
        ft.Column(spacing=8, controls=status_checks[6:8]),
    ])

    category_cols = ft.Row(spacing=24, controls=[
        ft.Column(spacing=8, controls=category_checks[0:2]),
        ft.Column(spacing=8, controls=category_checks[2:4]),
        ft.Column(spacing=8, controls=category_checks[4:6]),
    ])

    time_cols = ft.Row(spacing=24, controls=[
        ft.Column(spacing=8, controls=time_checks[0:2]),
        ft.Column(spacing=8, controls=time_checks[2:4]),
    ])

    def collect_selection():
        selected_status = [c.label for c in status_checks if c.value]
        selected_category = [c.label for c in category_checks if c.value]
        selected_time = [c.label for c in time_checks if c.value]
        return {
            "status": selected_status,
            "category": selected_category,
            "time": selected_time,
        }

    def _on_apply(e):
        sel = collect_selection()
        if on_apply:
            try:
                on_apply(sel)
            except TypeError:
                # older callers may expect no-arg handler
                on_apply()

    def _on_clear(e):
        # clear selections
        for c in status_checks + category_checks + time_checks:
            c.value = False
        if on_clear:
            try:
                on_clear()
            except TypeError:
                on_clear()

    content = ft.Column(spacing=16, controls=[
        ft.Text("Filter Laporan", style=TEXT_STYLE["t4"], color=NEUTRALS[800]),
        ft.Text("Status", style=TEXT_STYLE["p3"], color=NEUTRALS[500]),
        status_cols,
        ft.Text("Kategori", style=TEXT_STYLE["p3"], color=NEUTRALS[500]),
        category_cols,
        ft.Text("Waktu Unggah", style=TEXT_STYLE["p3"], color=NEUTRALS[500]),
        time_cols,
        # actions are provided to AlertDialog.actions to ensure consistent rendering
    ])
    return ft.AlertDialog(
        content=ft.Container(
            width=780,
            padding=ft.padding.symmetric(horizontal=32, vertical=24),
            content=content
        ),
        actions=[
            ft.TextButton("Hapus Laporan", on_click=_on_clear, style=ft.ButtonStyle(color=SECONDARY[500])),
            ft.ElevatedButton("Terapkan", on_click=_on_apply, bgcolor=SECONDARY[500])
        ],
        modal=True
    )

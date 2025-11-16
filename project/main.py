import flet as ft # mpor library flet
from views.issue_report_list_view import IssueReportListView # impor komponen
from views.beranda_view import BerandaView
from flet import Icons
from theme import  PRIMARY, NEUTRALS,SECONDARY, BASE, SUCCESS, WARNING, ERROR, FONT_FAMILY, FONT_SIZE, FONT_WEIGHT, TEXT_STYLE, RADIUS, SPACING, SHADOWS


def main(page: ft.Page):
    page.title = "Komplenin" # judul window
    page.add(IssueReportListView(page)) # membuat tampilan IssueReportListView, lalu tempel ke halaman utama
    page.bgcolor = BASE["white"]
    page.add(BerandaView(page))

ft.app(target=main, view=ft.AppView.FLET_APP) # menjalankan aplikasi Flet

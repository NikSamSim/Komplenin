import flet as ft # mpor library flet
from views.issue_report_list_view import IssueReportListView # impor komponen
from views.beranda_view import BerandaView


def main(page: ft.Page):
    page.title = "Komplenin" # judul window
    page.add(IssueReportListView(page)) # membuat tampilan IssueReportListView, lalu tempel ke halaman utama
    page.bgcolor = "#F9FAFB"
    page.add(BerandaView(page))

ft.app(target=main, view=ft.AppView.FLET_APP) # menjalankan aplikasi Flet

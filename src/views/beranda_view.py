import flet as ft
from views.components.side_bar import Sidebar
from views.components.search_bar import SearchBar
from views.components.button_profile import ProfileButton
from theme import SPACING
from views.components.issue_report_list_view import IssueReportListView

# Buat contoh aja, nanti ada lebih banyak data yang diambil dari entitas
sample_reports = [
    {
        "reporter": "Nama Pelapor",
        "title": "Judul Laporan",
        "description": "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Ut congue placerat nisl ac facilisis. Nam dictum aliquam condimentum. Sed tortor magna, varius sit amet efficitur in, suscipit a nibh. Donec vestibulum rutrum sapien in varius. Sed id pellentesque nisl. Praesent massa massa, commodo eu tellus eu, lacinia bibendum mauris. Fusce enim nunc, dignissim vitae purus sagittis, bibendum ornare ligula.",
        "location": "Lokasi contoh",
        "date": "5 November 2025",
        "image": "assets/images/sample.jpg"
    },
    {
        "reporter": "Nama Pelapor",
        "title": "Judul Laporan",
        "description": "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Ut congue placerat nisl ac facilisis. Nam dictum aliquam condimentum. Sed tortor magna, varius sit amet efficitur in, suscipit a nibh. Donec vestibulum rutrum sapien in varius. Sed id pellentesque nisl. Praesent massa massa, commodo eu tellus eu, lacinia bibendum mauris. Fusce enim nunc, dignissim vitae purus sagittis, bibendum ornare ligula.",
        "location": "Lokasi contoh",
        "date": "5 November 2025",
        "image": "assets/images/sample.jpg"
    },
]

class BerandaView(ft.Row):
    def __init__(self, page):
        super().__init__()
        self.page = page
        self.expand = True
        self.spacing = 0
        
        # Build the view
        self.controls = [
            # =============== SIDEBAR ===============
            Sidebar("beranda"),
            
            # =============== MAIN CONTENT AREA ===============
            ft.Container(
                expand=True,
                padding=ft.padding.only(
                    left=SPACING["lg"],
                    right=SPACING["md"],
                ),
                content=ft.Column(
                    expand=True,
                    spacing=SPACING["lg"],
                    controls=[
                        # ===== TOP BAR =====
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                SearchBar(),
                                ProfileButton(image_src=""),
                            ],
                        ),
                        
                        # ===== HALAMAN KONTEN =====
                        ft.Container(
                            expand=True,
                            content=IssueReportListView(sample_reports)
                        )
                    ],
                ),
            )
        ]
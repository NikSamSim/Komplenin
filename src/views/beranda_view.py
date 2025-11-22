import flet as ft
from views.components.side_bar import Sidebar
from views.components.search_bar import SearchBar
from views.components.button_profile import ProfileButton
from theme import SPACING, NEUTRALS, RADIUS
from views.components.issue_report_list_view import IssueReportListView
from views.components.issue_report_detail_view import DetailLaporanView
from views.components.button_icon import IconButton

 # Buat contoh aja, nanti ada lebih banyak data yang diambil dari entitas
sample_reports = [
    {
        "reporter": "Nama Pelapor",
        "title": "Judul Laporan",
        "category": "Fasilitas Umum",
        "description": "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Ut congue placerat nisl ac facilisis. Nam dictum aliquam condimentum. Sed tortor magna, varius sit amet efficitur in, suscipit a nibh. Donec vestibulum rutrum sapien in varius. Sed id pellentesque nisl. Praesent massa massa, commodo eu tellus eu, lacinia bibendum mauris. Fusce enim nunc, dignissim vitae purus sagittis, bibendum ornare ligula.",
        "location": "Lokasi contoh",
        "date": "5 November 2025",
        "status": "Diterima",
        "image": "assets/images/sample.jpg",
        "support_count": 5,
        "comment_count": 3,
        "solution_up_count": 2,
        "solution_down_count": 0,
        "is_owner": False,
        "user_role": "warga",
        "is_logged_in_user": True,
        "comments": [],
        "current_user_profile_picture": "",
        "current_user_id": None,
    },
    {
        "reporter": "Nama Pelapor",
        "title": "Judul Laporan",
        "category": "Lingkungan",
        "description": "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Ut congue placerat nisl ac facilisis. Nam dictum aliquam condimentum. Sed tortor magna, varius sit amet efficitur in, suscipit a nibh. Donec vestibulum rutrum sapien in varius. Sed id pellentesque nisl. Praesent massa massa, commodo eu tellus eu, lacinia bibendum mauris. Fusce enim nunc, dignissim vitae purus sagittis, bibendum ornare ligula.",
        "location": "Lokasi contoh",
        "date": "5 November 2025",
        "status": "Sedang Diverifikasi",
        "image": "assets/images/sample.jpg",
        "support_count": 8,
        "comment_count": 5,
        "solution_up_count": 0,
        "solution_down_count": 0,
        "is_owner": False,
        "user_role": "warga",
        "is_logged_in_user": True,
        "comments": [],
        "current_user_profile_picture": "",
        "current_user_id": None,
    },
]


def BerandaView(page):

    # Dialog for showing issue report detail
    detail_dialog = ft.AlertDialog(
        modal=True,
        content_padding=0,
        content=None,
        actions=[],
        bgcolor=NEUTRALS[50],
    )
    
    # Add dialog to page overlay
    if detail_dialog not in page.overlay:
        page.overlay.append(detail_dialog)
    
    # Function to open detail dialog
    def open_detail_dialog(report_data):
        """Open a dialog showing the detail view of an issue report"""
        
        # Function to close dialog
        def close_dialog():
            detail_dialog.open = False
            page.update()
        
        # Close button
        close_button = IconButton(
            icon=ft.Icons.CLOSE_ROUNDED,
            size=20,
            on_click=lambda e: close_dialog(),
        )
        
        # Dialog header with close button
        dialog_header = ft.Container(
            padding=ft.padding.all(20),
            bgcolor="white",
            border=ft.border.only(bottom=ft.border.BorderSide(1, NEUTRALS[200])),
            content=ft.Row(
                controls=[
                    ft.Text(
                        "Detail Laporan",
                        style=ft.TextStyle(size=24, weight=ft.FontWeight.BOLD, color=NEUTRALS[900]),
                    ),
                    ft.Container(expand=True),
                    close_button,
                ],
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
        )
        
        # Detail view content
        detail_content = DetailLaporanView(
            page=page,
            reporter=report_data.get("reporter", ""),
            title=report_data.get("title", ""),
            category=report_data.get("category", ""),
            description=report_data.get("description", ""),
            location=report_data.get("location", ""),
            date=report_data.get("date", ""),
            status=report_data.get("status", ""),
            image_src=report_data.get("image", ""),
            support_count=report_data.get("support_count", 0),
            comment_count=report_data.get("comment_count", 0),
            solution_up_count=report_data.get("solution_up_count", 0),
            solution_down_count=report_data.get("solution_down_count", 0),
            is_logged_in_user=report_data.get("is_logged_in_user", False),
            is_owner=report_data.get("is_owner", False),
            comments=report_data.get("comments", []),
            current_user_profile_picture=report_data.get("current_user_profile_picture", ""),
            current_user_id=report_data.get("current_user_id", None),
            on_support_click=None,
            on_solution_up_click=None,
            on_solution_down_click=None,
            on_send_comment=None,
            on_delete_comment=None,
        )
        
        # Dialog content container
        dialog_width = min(1400, (page.width * 0.95) if page.width else 1400)
        dialog_height = min(900, (page.height * 0.95) if page.height else 900)
        
        detail_dialog.content = ft.Container(
            width=dialog_width,
            height=dialog_height,
            border_radius=RADIUS["lg"],
            bgcolor="white",
            clip_behavior=ft.ClipBehavior.HARD_EDGE,
            content=ft.Column(
                expand=True,
                spacing=0,
                controls=[
                    dialog_header,
                    ft.Container(
                        expand=True,
                        content=detail_content,
                    ),
                ],
            ),
        )
        
        detail_dialog.open = True
        page.update()
    
    return ft.Row(
        expand=True,
        spacing=0,
        controls=[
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
                            content=IssueReportListView(
                                page,
                                sample_reports,
                                on_detail_click=open_detail_dialog
                            )
                        )
                    ],
                ),
            )
        ]
    )

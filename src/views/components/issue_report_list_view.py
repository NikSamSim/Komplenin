import flet as ft
from views.components.issue_report_card import IssueReportCard
from views.components.issue_report_detail_view import DetailLaporanView
from views.components.button_icon import IconButton
from theme import NEUTRALS, RADIUS


class IssueReportListView(ft.Container):

    def __init__(self, page, reports, on_detail_click=None):
        super().__init__()

        self.page = page
        self.expand = True

        # Dialog for showing issue report detail
        # Initialize with a title to pass Flet's validation (requires title, content, or actions)
        self.detail_dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text(""),  # Empty title as placeholder, will be replaced by custom header
            content_padding=0,
            content=None,
            actions=[],
            bgcolor=NEUTRALS[50],
        )
        
        # Add dialog to page overlay
        if self.detail_dialog not in self.page.overlay:
            self.page.overlay.append(self.detail_dialog)

        # Function to open detail dialog
        def open_detail_dialog(report_data):
            """Open a dialog showing the detail view of an issue report"""
            
            # Function to close dialog
            def close_dialog():
                self.detail_dialog.open = False
                self.page.update()
            
            # Close button
            close_button = IconButton(
                icon=ft.Icons.CLOSE_ROUNDED,
                size=20,
                on_click=lambda: close_dialog(),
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
            
            # Dummy comments data for testing
            dummy_comments = [
                {
                    "id": 1,
                    "user_id": 1,
                    "sender_name": "John Doe",
                    "sender_profile_picture": "",
                    "content": "Laporan ini sangat membantu! Semoga segera ditindaklanjuti.",
                    "upload_time": "2 jam yang lalu"
                },
                {
                    "id": 2,
                    "user_id": 2,
                    "sender_name": "Jane Smith",
                    "sender_profile_picture": "",
                    "content": "Saya juga mengalami masalah serupa di lokasi yang berbeda.",
                    "upload_time": "5 jam yang lalu"
                },
                {
                    "id": 3,
                    "user_id": 3,
                    "sender_name": "Budi Santoso",
                    "sender_profile_picture": "",
                    "content": "Terima kasih sudah melaporkan. Ini penting untuk perbaikan fasilitas umum.",
                    "upload_time": "1 hari yang lalu"
                }
            ]
            
            # Detail view content using DetailLaporanView (63/37 split)
            detail_content = DetailLaporanView(
                page=self.page,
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
                comments=report_data.get("comments", dummy_comments),  # Use dummy data if no comments
                current_user_profile_picture=report_data.get("current_user_profile_picture", ""),
                current_user_id=report_data.get("current_user_id", None),
                on_support_click=None,
                on_solution_up_click=None,
                on_solution_down_click=None,
                on_send_comment=None,
                on_delete_comment=None,
            )
            
            # Dialog content container
            dialog_width = min(1400, (self.page.width * 0.95) if self.page.width else 1400)
            dialog_height = min(900, (self.page.height * 0.95) if self.page.height else 900)
            
            # Verify detail_content is valid
            if detail_content is None:
                detail_content = ft.Text("Error: Could not load detail content")
            
            # Create the dialog content container
            dialog_content_container = ft.Container(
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
            
            # Ensure dialog is closed before setting new content
            self.detail_dialog.open = False
            
            # Set the content - this must be set before opening
            self.detail_dialog.content = dialog_content_container
            # Remove the placeholder title since we have custom header
            self.detail_dialog.title = None
            
            # Verify content is properly set
            assert self.detail_dialog.content is not None, "Dialog content must not be None"
            
            # Now open the dialog
            self.detail_dialog.open = True
            self.page.update()
            
            # Call the original callback if provided
            if on_detail_click:
                on_detail_click(report_data)

        self.content = ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=20,
            controls=[
                # Buat contoh aja, nanti ada lebih banyak data yang diambil dari entitas
                IssueReportCard(
                    reporter=item.get("reporter", ""),
                    title=item.get("title", ""),
                    category=item.get("category", ""),
                    description=item.get("description", ""),
                    location=item.get("location", ""),
                    date=item.get("date", ""),
                    status=item.get("status", ""),
                    image_src=item.get("image", ""),
                    support_count=item.get("support_count", 0),
                    comment_count=item.get("comment_count", 0),
                    solution_up_count=item.get("solution_up_count", 0),
                    solution_down_count=item.get("solution_down_count", 0),
                    is_owner=item.get("is_owner", False),
                    user_role=item.get("user_role", "warga"),
                    on_detail_click=lambda report=item: open_detail_dialog(report),
                )
                for item in reports
            ]
        )

    def set_reports(self, reports, callbacks=None):
        """
        Update the list of reports displayed. `reports` is a list of dicts
        with keys compatible with IssueReportCard. `callbacks` is a dict with
        optional keys: on_support, on_comment, on_solution_up, on_solution_down
        Each callback will be called without args; if controller needs ids,
        use closures when passing callbacks.
        """
        callbacks = callbacks or {}
        controls = []
        for item in reports:
            controls.append(
                IssueReportCard(
                    reporter=item.get("reporter", ""),
                    title=item.get("title", ""),
                    description=item.get("description", ""),
                    location=item.get("location", ""),
                    date=item.get("date", ""),
                    status=item.get("status", ""),
                    image_src=item.get("image", ""),
                    support_count=item.get("support_vote_count", 0),
                    comment_count=item.get("comment_count", 0),
                    solution_up_count=item.get("solution_up_vote_count", 0),
                    solution_down_count=item.get("solution_down_vote_count", 0),
                    is_owner=item.get("is_owner", False),
                    user_role=item.get("user_role", "warga"),
                    is_support_active=item.get("current_user_support_voted", False),
                    is_solution_up_active=(item.get("current_user_solution_vote_type") == 1),
                    is_solution_down_active=(item.get("current_user_solution_vote_type") == -1),
                    on_support=item.get("on_support", callbacks.get("on_support")),
                    on_comment=item.get("on_comment", callbacks.get("on_comment")),
                    on_solution_up=item.get("on_solution_up", callbacks.get("on_solution_up")),
                    on_solution_down=item.get("on_solution_down", callbacks.get("on_solution_down")),
                )
            )

        self.content.controls = controls
        try:
            self.update()
        except Exception:
            pass

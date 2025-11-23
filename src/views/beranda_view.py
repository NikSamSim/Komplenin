import flet as ft
from views.components.side_bar import Sidebar
from views.components.search_bar import SearchBar
from views.components.button_profile import ProfileButton
from theme import SPACING
from views.components.issue_report_list_view import IssueReportListView
from controllers.issue_report_list_controller import IssueReportListController
from controllers.session_controller import SessionController
from models.entities.user import User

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
                            content=ft.Container()  # placeholder, will be replaced by load_reports
                        )
                    ],
                ),
            )
        ]
        # container can be replaced later when loading from controller
        self.list_container = None

        # Auto-login a dev user if no session exists so voting features can be tested
        if SessionController.get_user() is None:
            dev_user = User({
                "id": 1,
                "name": "Dev User",
                "role": "citizen",
                "is_registered": 0,
                "national_id": "000",
                "mother_name": "dev",
                "family_card_id": "000",
            })
            SessionController.login(dev_user)

        # load live reports (replace placeholder view)
        self.load_reports()

    def load_reports(self):
        resp = IssueReportListController.get_all_issue_reports()
        items = []
        if isinstance(resp, dict) and resp.get("ok"):
            items = resp.get("issue_reports", [])

        # replace the sample container with actual list view
        # find the main container in controls and set its last control
        main_container = self.controls[1]
        # main_container.content is a Column; replace its last control
        if hasattr(main_container, "content") and isinstance(main_container.content, ft.Column):
            col = main_container.content
            # replace the last control (the previous container) with new list
            new_list = IssueReportListView(items, refresh_callback=self.load_reports)
            col.controls[-1] = new_list
            # keep reference for later
            self.list_container = new_list
            # attempt to update; if the column is not yet attached to the page this will raise
            # AssertionError (Column Control must be added to the page first) — ignore then
            try:
                col.update()
            except AssertionError:
                pass
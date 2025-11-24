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

class BerandaView(ft.Container):
    def __init__(self, page: ft.Page):
        super().__init__()
        self.page = page
        self.expand = True
        
        # state
        self.search = None
        self.sort = None
        self.filter_params = {}

        # components
        self.search_bar = SearchBar(on_search=self._on_search_change, on_sort=self._on_sort_change, on_filter=self._on_filter_click)
        self.profile_btn = ProfileButton(image_src="")
        self.list_view = IssueReportListView([])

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
                ft.Container(expand=True, content=self.list_view)
            ]
        )

        # load initial data
        self.load_reports()

    def _on_search_change(self, value: str):
        self.search = value or None
        self.load_reports()

    def _on_sort_change(self, value: str):
        self.sort = value or None
        self.load_reports()

    def _on_filter_click(self):
        # show filter popup
        def apply_handler(selection=None):
            # selection is a dict: {"status": [...], "category": [...], "time": [...]}
            if isinstance(selection, dict):
                # pick first selected category/status if present (DAO currently expects single value)
                cat = selection.get("category") or []
                stat = selection.get("status") or []
                self.filter_params = {}
                if len(cat) > 0:
                    self.filter_params["category"] = cat[0].lower()
                if len(stat) > 0:
                    self.filter_params["status"] = stat[0].lower()

            # close dialog and reload
            try:
                self.page.dialog.open = False
                self.page.update()
            except Exception:
                pass
            self.load_reports()

        def clear_handler(e=None):
            try:
                self.page.dialog.open = False
                self.page.update()
            except Exception:
                pass
            self.filter_params = {}
            self.load_reports()

        self.page.dialog = FilterPopup(on_apply=apply_handler, on_clear=clear_handler)
        self.page.dialog.open = True
        self.page.update()

    def load_reports(self):
        try:
            res = IssueReportListController.get_all_issue_reports(search=self.search, sort=self.sort, category=self.filter_params.get("category"), status=self.filter_params.get("status"))

            # normalize different possible controller responses
            reports = []
            if isinstance(res, dict):
                if res.get("ok"):
                    reports = res.get("issue_reports", [])
                else:
                    # fallback: try raw controller that returns IssueReport objects
                    try:
                        raw = IssueReportController.get_all_issue_reports()
                        reports = [ir.to_api_dict() for ir in raw]
                    except Exception:
                        reports = []
            elif isinstance(res, list):
                # could be list of IssueReport objects or dicts
                if len(res) > 0 and hasattr(res[0], 'to_api_dict'):
                    reports = [ir.to_api_dict() for ir in res]
                else:
                    reports = res
            else:
                reports = []

            # no logging output here by design

            # transform to expected keys for IssueReportListView
            transformed = []
            for r in reports:
                transformed.append({
                    "reporter": r.get("issue_reporter_name", "").split("_")[0],
                    "title": r.get("title", ""),
                    "description": r.get("description", ""),
                    "location": r.get("location", ""),
                    "date": (r.get("upload_time") or "")[:10],
                    "image": r.get("image_path", ""),
                    "support_vote_count": r.get("support_vote_count", 0),
                    "comment_count": r.get("comment_count", 0),
                    "solution_up_vote_count": r.get("solution_up_vote_count", 0),
                    "solution_down_vote_count": r.get("solution_down_vote_count", 0),
                    "current_user_support_voted": r.get("current_user_support_voted", 0),
                    "current_user_solution_vote_type": r.get("current_user_solution_vote_type", None),
                    "status": r.get("latest_status", "")
                })

            # create callbacks using closures
            def make_support_cb(issue_id):
                def cb():
                    try:
                        IssueReportListController.toggle_support_vote(issue_id)
                        self.load_reports()
                    except Exception:
                        pass
                return cb

            def make_solution_up_cb(issue_id):
                def cb():
                    try:
                        IssueReportListController.up_vote_solution_vote(issue_id)
                        self.load_reports()
                    except Exception:
                        pass
                return cb

            def make_solution_down_cb(issue_id):
                def cb():
                    try:
                        IssueReportListController.down_vote_solution_vote(issue_id)
                        self.load_reports()
                    except Exception:
                        pass
                return cb

            # Because controllers expect issue_report_id, but IssueReportListView expects callbacks without args,
            # we build per-item callbacks and assign when transforming list (attach id)
            # Update transformed items to include callbacks
            for idx, r in enumerate(reports):
                iid = r.get("id")
                transformed[idx]["on_support"] = make_support_cb(iid)
                transformed[idx]["on_solution_up"] = make_solution_up_cb(iid)
                transformed[idx]["on_solution_down"] = make_solution_down_cb(iid)

            # prepare callbacks mapping passed to set_reports (these callbacks will be reused but item-level closures are embedded in report dict)
            callbacks = {
                "on_support": None,
                "on_comment": None,
                "on_solution_up": None,
                "on_solution_down": None,
            }

            # IssueReportListView.set_reports expects callbacks dict; we will instead inject callbacks directly via report dict
            # to keep compatibility, wrap each report's callback into a no-arg lambda when passing to IssueReportCard via set_reports
            wrapped = []
            for tr in transformed:
                wrapped.append({
                    **tr,
                    "on_support": tr.get("on_support"),
                    "on_solution_up": tr.get("on_solution_up"),
                    "on_solution_down": tr.get("on_solution_down"),
                })

            # Now set reports (IssueReportListView will pass callbacks if present)
            self.list_view.set_reports(wrapped, callbacks={})
            try:
                self.update()
            except Exception:
                pass

        except Exception:
              # fallback: empty list
              self.list_view.set_reports([], callbacks={})
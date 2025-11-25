import flet as ft
from views.components.header import HeaderWithSearch 
from theme import SPACING, NEUTRALS, BASE, RADIUS, SHADOWS, PADDING
from views.components.issue_report_list_view import IssueReportListView
from views.components.filter_popup import FilterPopup
from controllers.issue_report_list_controller import IssueReportListController
from controllers.issue_report_controller import IssueReportController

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
        self.list_view = IssueReportListView(page, [])

        self.header = HeaderWithSearch(
            page=page,
            on_search=self._on_search_change,
            on_sort=self._on_sort_change,
            on_filter=self._on_filter_click
        )

        self.content = ft.Container(
            expand=True,
            bgcolor=NEUTRALS[50],
            padding=ft.padding.all(SPACING['lg']),
            content=ft.Column(
                expand=True,
                spacing=SPACING["lg"],
                controls=[
                    self.header,
                    ft.Container(
                        expand=True,
                        bgcolor=BASE["white"],
                        border_radius=RADIUS["lg"],
                        padding=PADDING["lg"],
                        shadow=SHADOWS["elevation_1"],
                        content=self.list_view
                    )
                ]
            )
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
            if isinstance(selection, dict):
                cat = selection.get("category") or []
                stat = selection.get("status") or []
                self.filter_params = {}
                if len(cat) > 0:
                    self.filter_params["category"] = cat[0].lower()
                if len(stat) > 0:
                    self.filter_params["status"] = stat[0].lower()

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
            res = IssueReportListController.get_all_issue_reports(
                search=self.search,
                sort=self.sort,
                category=self.filter_params.get("category"),
                status=self.filter_params.get("status")
            )

            reports = []
            if isinstance(res, dict):
                if res.get("ok"):
                    reports = res.get("issue_reports", [])
                else:
                    try:
                        raw = IssueReportController.get_all_issue_reports()
                        reports = [ir.to_api_dict() for ir in raw]
                    except:
                        reports = []
            elif isinstance(res, list):
                if len(res) > 0 and hasattr(res[0], 'to_api_dict'):
                    reports = [ir.to_api_dict() for ir in res]
                else:
                    reports = res

            transformed = []
            for r in reports:
                transformed.append({
                    "id": r.get("id"),
                    "reporter": r.get("issue_reporter_name", "").split("_")[0],
                    "title": r.get("title", ""),
                    "category": r.get("category", ""),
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
                    "status": r.get("latest_status", ""),
                    "is_logged_in_user": r.get("current_user_support_voted") is not None,
                })

            # callbacks
            def make_support_cb(issue_id):
                def cb():
                    try:
                        IssueReportListController.toggle_support_vote(issue_id)
                        self.load_reports()
                    except:
                        pass
                return cb

            def make_solution_up_cb(issue_id):
                def cb():
                    try:
                        IssueReportListController.up_vote_solution_vote(issue_id)
                        self.load_reports()
                    except:
                        pass
                return cb

            def make_solution_down_cb(issue_id):
                def cb():
                    try:
                        IssueReportListController.down_vote_solution_vote(issue_id)
                        self.load_reports()
                    except:
                        pass
                return cb

            for idx, r in enumerate(reports):
                iid = r.get("id")
                transformed[idx]["on_support"] = make_support_cb(iid)
                transformed[idx]["on_solution_up"] = make_solution_up_cb(iid)
                transformed[idx]["on_solution_down"] = make_solution_down_cb(iid)

            self.list_view.set_reports(transformed, callbacks={})
            try:
                self.update()
            except:
                pass

        except Exception:
            self.list_view.set_reports([], callbacks={})

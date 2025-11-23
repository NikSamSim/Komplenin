import flet as ft
from views.components.side_bar import Sidebar
from views.components.search_bar import SearchBar
from views.components.button_profile import ProfileButton
from theme import SPACING, TEXT_STYLE, NEUTRALS
from views.components.issue_report_list_view import IssueReportListView
from views.components.filter_popup import FilterPopup
from controllers.issue_report_list_controller import IssueReportListController
from controllers.issue_report_controller import IssueReportController
import traceback


class BerandaView(ft.Container):
    def __init__(self, page: ft.Page):
        super().__init__()
        self.page = page
        self.expand = True
        self.padding = ft.padding.only(left=SPACING["lg"], right=SPACING["md"]) 

        # state
        self.search = None
        self.sort = None
        self.filter_params = {}

        # components
        self.search_bar = SearchBar(on_search=self._on_search_change, on_sort=self._on_sort_change, on_filter=self._on_filter_click)
        self.profile_btn = ProfileButton(image_src="")
        self.list_view = IssueReportListView([])

        # layout
        self.content = ft.Column(
            expand=True,
            spacing=SPACING["lg"],
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        self.search_bar,
                        self.profile_btn,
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
                    print("[BerandaView] filtered fetch failed, falling back to raw fetch:", res.get("message"))
                    try:
                        raw = IssueReportController.get_all_issue_reports()
                        reports = [ir.to_api_dict() for ir in raw]
                    except Exception as e:
                        print("[BerandaView] fallback raw fetch failed:", e)
                        traceback.print_exc()
                        reports = []
            elif isinstance(res, list):
                # could be list of IssueReport objects or dicts
                if len(res) > 0 and hasattr(res[0], 'to_api_dict'):
                    reports = [ir.to_api_dict() for ir in res]
                else:
                    reports = res
            else:
                reports = []

            print(f"[BerandaView] loading {len(reports)} reports")

            # transform to expected keys for IssueReportListView
            transformed = []
            for r in reports:
                transformed.append({
                    "reporter": r.get("issue_reporter_name", ""),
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
            # fallback: empty list and log
            print("[BerandaView] Exception while loading reports:")
            traceback.print_exc()
            self.list_view.set_reports([], callbacks={})
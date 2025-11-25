import flet as ft
from views.components.side_bar import Sidebar
from views.components.search_bar import SearchBar
from views.components.button_profile import ProfileButton
from theme import SPACING, TEXT_STYLE, NEUTRALS
from views.components.issue_report_list_view import IssueReportListView
from views.components.filter_popup import FilterPopup
from controllers.issue_report_list_controller import IssueReportListController
from controllers.issue_report_controller import IssueReportController
from controllers.session_controller import SessionController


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
        self.profile_btn = ProfileButton(image_src="", on_click=lambda: page.go("/profile"))
        self.list_view = IssueReportListView(page, [])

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

            current_user = SessionController.get_user()
            current_user_role = current_user.get_role() if current_user else "guest"
            current_user_id = current_user.get_id() if current_user else None
            current_user_profile_picture = ""
            if current_user and hasattr(current_user, "get_image_path"):
                current_user_profile_picture = current_user.get_image_path() or ""
            is_citizen = current_user_role in ("citizen", "warga")

            # transform to expected keys for IssueReportListView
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
                    "is_logged_in_user": is_citizen,
                    "user_role": current_user_role,
                    "current_user_profile_picture": current_user_profile_picture,
                    "current_user_id": current_user_id,
                })

            # create callbacks using closures
            def _handle_list_action(action_callable, label):
                print(f"[BerandaView] Executing {label}")
                try:
                    res = action_callable()
                    if isinstance(res, dict) and not res.get("ok", True):
                        raise Exception(res.get("message", "Aksi gagal diproses"))
                    else:
                        print(f"[BerandaView] {label} success")
                    # on success, reload reports
                    self.load_reports()
                except Exception as e:
                    # surface error to user and re-raise so button UI can revert
                    print(f"[BerandaView] {label} failed: {e}")
                    self._show_error(str(e))
                    raise

            def make_support_cb(issue_id):
                return lambda: _handle_list_action(lambda: IssueReportListController.toggle_support_vote(issue_id), f"support issue {issue_id}")

            def make_solution_up_cb(issue_id):
                return lambda: _handle_list_action(lambda: IssueReportListController.up_vote_solution_vote(issue_id), f"solution up issue {issue_id}")

            def make_solution_down_cb(issue_id):
                return lambda: _handle_list_action(lambda: IssueReportListController.down_vote_solution_vote(issue_id), f"solution down issue {issue_id}")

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

    def _show_error(self, message):
        self.page.snack_bar = ft.SnackBar(
            content=ft.Text(message or "Terjadi kesalahan"),
            bgcolor="red"
        )
        self.page.snack_bar.open = True
        self.page.update()
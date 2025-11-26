import flet as ft
from views.components.header import HeaderWithSearch 
from theme import SPACING, NEUTRALS, BASE, RADIUS, SHADOWS, PADDING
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
        self.search = None
        self.sort = None
        self.filter_params = {}
        # components
        self.header = HeaderWithSearch(
            page=page,
            on_search=self._on_search_change,
            on_sort=self._on_sort_change,
            on_filter=self._on_filter_click
        )

        self.list_view = IssueReportListView(page, [], on_detail_click=self._handle_detail_update)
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

        self.load_reports()

    def _on_search_change(self, value: str):
        self.search = value or None
        self.load_reports()

    def _on_sort_change(self, value: str):
        self.sort = value or None
        self.load_reports()

    def _on_filter_click(self):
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

            current_user = SessionController.get_user()
            current_user_role = current_user.get_role() if current_user else "guest"
            current_user_id = current_user.get_id() if current_user else None
            current_user_profile_picture = ""
            if current_user and hasattr(current_user, "get_image_path"):
                current_user_profile_picture = current_user.get_image_path() or ""
            
            is_citizen = current_user_role in ("citizen", "warga")
            print(f"[BerandaView] user_role={current_user_role} user_id={current_user_id}")
            transformed = []
            for r in reports:
                owner_id = r.get("user_id")
                is_owner = bool(current_user_id and owner_id and str(owner_id) == str(current_user_id))
                print(f"[BerandaView] issue_id={r.get('id')} owner_id={owner_id} is_owner={is_owner} status={r.get('latest_status')}")
                transformed.append({
                    "id": r.get("id"),
                    "reporter": r.get("issue_reporter_name", "").split("_")[0],
                    "reporter_id": owner_id,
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
                    "is_owner": is_owner,
                    "current_user_profile_picture": current_user_profile_picture,
                    "current_user_id": current_user_id,
                })

            def _handle_list_action(action_callable, label):
                # print(f"[BerandaView] Executing {label}")
                try:
                    res = action_callable()
                    if isinstance(res, dict) and not res.get("ok", True):
                        raise Exception(res.get("message", "Aksi gagal diproses"))
                    else:
                        pass
                    self.load_reports()
                except Exception as e:
                    # print(f"[BerandaView] {label} failed: {e}")
                    self._show_error(str(e))

            def make_support_cb(issue_id):
                return lambda: _handle_list_action(lambda: IssueReportListController.toggle_support_vote(issue_id), f"support issue {issue_id}")

            def make_solution_up_cb(issue_id):
                 return lambda: _handle_list_action(lambda: IssueReportListController.up_vote_solution_vote(issue_id), f"solution up issue {issue_id}")
            
            def make_solution_down_cb(issue_id):
                 return lambda: _handle_list_action(lambda: IssueReportListController.down_vote_solution_vote(issue_id), f"solution down issue {issue_id}")
            
            # Mapping callbacks ke data
            wrapped = []
            for tr in transformed:
                iid = tr.get("id")
                wrapped.append({
                     **tr,
                     "on_support": make_support_cb(iid),
                     "on_solution_up": make_solution_up_cb(iid),
                     "on_solution_down": make_solution_down_cb(iid),
                })

            self.list_view.set_reports(wrapped, callbacks={}, on_detail_click=self._handle_detail_update)
            
            try:
                 self.update()
            except:
                 pass

        except Exception as e:
             print(f"Error loading reports: {e}")
             self.list_view.set_reports([], callbacks={})

    def _show_error(self, message):
        self.page.snack_bar = ft.SnackBar(
            content=ft.Text(message or "Terjadi kesalahan"),
            bgcolor="red"
        )
        self.page.snack_bar.open = True
        self.page.update()

    def _handle_detail_update(self, *_):
        self.load_reports()

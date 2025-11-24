import flet as ft
from views.components.search_bar import SearchBar
from views.components.button_profile import ProfileButton
from views.components.issue_report_list_view import IssueReportListView
from views.components.issue_report_detail_view import open_detail_dialog  
from controllers.activity_history_controller import ActivityHistoryController
from controllers.comment_controller import CommentController
from controllers.issue_report_controller import IssueReportController
from controllers.session_controller import SessionController
from theme import *

class ActivityHistoryView(ft.Container):
    def __init__(self, page: ft.Page):
        super().__init__()
        self.page = page
        self.expand = True
        self.current_user = SessionController.get_user()        
    
        self.search_bar = SearchBar(on_search=self._on_search)
        self.profile_btn = ProfileButton(image_src="")

        self.list_view_my_reports = IssueReportListView(page, [])
        self.list_view_support = IssueReportListView(page, [])
        self.list_view_solution = IssueReportListView(page, [])
        
        self.list_view_comments = ft.ListView(
            expand=True,
            spacing=16,
            padding=ft.padding.only(bottom=24)
        )

        self.tabs = ft.Tabs(
            selected_index=0,
            animation_duration=300,
            indicator_color=PRIMARY[500],
            label_color=PRIMARY[600],
            unselected_label_color=NEUTRALS[400],
            divider_color="transparent",
            on_change=self._on_tab_change,
            tabs=[
                ft.Tab(
                    text="Laporan Saya", 
                    icon=ft.Icons.DESCRIPTION_OUTLINED,
                    content=ft.Container(
                        padding=ft.padding.only(top=20),
                        content=self.list_view_my_reports
                    )
                ),
                ft.Tab(
                    text="Komentar", 
                    icon=ft.Icons.CHAT_BUBBLE_OUTLINE,
                    content=ft.Container(
                        padding=ft.padding.only(top=20),
                        content=self.list_view_comments
                    )
                ),
                ft.Tab(
                    text="Support Vote", 
                    icon=ft.Icons.THUMB_UP_OUTLINED, # Support tetap outlined
                    content=ft.Container(
                        padding=ft.padding.only(top=20),
                        content=self.list_view_support
                    )
                ),
                ft.Tab(
                    text="Solution Vote", 
                    icon=ft.Icons.THUMB_UP,
                    content=ft.Container(
                        padding=ft.padding.only(top=20),
                        content=self.list_view_solution
                    )
                ),
            ]
        )
        self.content = ft.Row(
            expand=True,
            spacing=0,
            controls=[
                ft.Container(
                    expand=True,
                    bgcolor=NEUTRALS[50],
                    padding=ft.padding.all(SPACING['lg']),
                    content=ft.Column(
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
                            ft.Column(
                                spacing=4,
                                controls=[
                                    ft.Text("Riwayat Aktivitas", style=TEXT_STYLE["t2"], color=NEUTRALS[800]),
                                ]
                            ),
                            ft.Container(
                                expand=True,
                                bgcolor=BASE["white"],
                                border_radius=RADIUS["lg"],
                                padding=PADDING["lg"],
                                shadow=SHADOWS["elevation_1"],
                                content=self.tabs
                            )
                        ]
                    )
                )
            ]
        )
        self._load_my_reports()

    def _on_search(self, query):
        print(f"Searching: {query}")

    def _on_tab_change(self, e):
        idx = e.control.selected_index
        if idx == 0:
            self._load_my_reports()
        elif idx == 1:
            self._load_comments()
        elif idx == 2:
            self._load_support_votes()
        elif idx == 3:
            self._load_solution_votes()

    def _delete_comment(self, comment_id):
        try:
            res = ActivityHistoryController.remove_comment(comment_id)
            if res.get("ok"):
                self.page.snack_bar = ft.SnackBar(ft.Text("Komentar berhasil dihapus"), bgcolor=SUCCESS[500])
                self.page.snack_bar.open = True
                self.page.update()
                self._load_comments() 
            else:
                raise Exception(res.get("message"))
        except Exception as e:
            self.page.snack_bar = ft.SnackBar(ft.Text(f"Gagal menghapus: {str(e)}"), bgcolor=ERROR[500])
            self.page.snack_bar.open = True
            self.page.update()

    def _open_report_dialog(self, report_id):
        if not report_id:
            return

        try:
            report = IssueReportController.get_issue_report_detail(report_id)
            is_owner = False
            current_user_id = self.current_user.get_id() if self.current_user else None
            if current_user_id and report.get_user_id() == current_user_id:
                is_owner = True
            status_val = report.get_latest_status()
            status_str = getattr(status_val, "status", status_val) if not isinstance(status_val, str) else status_val

            report_data = {
                "id": report.get_id(),
                "reporter": report.get_issue_reporter_name().replace("_", " "),
                "title": report.get_title(),
                "category": report.get_category(),
                "description": report.get_description(),
                "location": report.get_location(),
                "date": str(report.get_upload_time())[:10],
                "image": report.get_image_path(),
                "status": status_str,
                
                "support_count": report.get_support_vote_count(),
                "comment_count": report.get_comment_count(), 
                "solution_up_count": report.get_solution_up_vote_count(),
                "solution_down_count": report.get_solution_down_vote_count(),
                
                "is_logged_in_user": True,
                "is_owner": is_owner,
                "current_user_id": current_user_id,
                "comments": None 
            }
            open_detail_dialog(self.page, report_data)

        except Exception as e:
            print(f"Gagal membuka detail: {e}")
            self.page.snack_bar = ft.SnackBar(ft.Text(f"Gagal memuat detail: {str(e)}"), bgcolor=ERROR[500])
            self.page.snack_bar.open = True
            self.page.update()


    def _transform_data(self, raw_reports):
        transformed = []
        for r in raw_reports:
            item = r if isinstance(r, dict) else r.to_api_dict()
            transformed.append({
                "id": item.get("id"),
                "reporter": item.get("issue_reporter_name", "").split("_")[0],
                "title": item.get("title", ""),
                "category": item.get("category", ""),
                "description": item.get("description", ""),
                "location": item.get("location", ""),
                "date": (item.get("upload_time") or "")[:10],
                "image": item.get("image_path", ""),
                "support_vote_count": item.get("support_vote_count", 0),
                "comment_count": item.get("comment_count", 0),
                "solution_up_vote_count": item.get("solution_up_vote_count", 0),
                "solution_down_vote_count": item.get("solution_down_vote_count", 0),
                "current_user_support_voted": item.get("current_user_support_voted", 0),
                "current_user_solution_vote_type": item.get("current_user_solution_vote_type", None),
                "status": item.get("latest_status", {}).get("status") if isinstance(item.get("latest_status"), dict) else item.get("latest_status", ""),
                "is_logged_in_user": True,
            })
        wrapped = []
        for tr in transformed:
            iid = tr.get("id")
            wrapped.append({
                **tr,
                "on_support": lambda i=iid: self._refresh_after_action(lambda: ActivityHistoryController.toggle_support_vote(i)),
                "on_solution_up": lambda i=iid: self._refresh_after_action(lambda: ActivityHistoryController.up_vote_solution_vote(i)),
                "on_solution_down": lambda i=iid: self._refresh_after_action(lambda: ActivityHistoryController.down_vote_solution_vote(i)),
            })
        return wrapped

    def _refresh_after_action(self, action_func):
        action_func()
        self._on_tab_change(ft.Control(selected_index=self.tabs.selected_index))

    def _load_my_reports(self):
        try:
            res = ActivityHistoryController.activity_history_by_uploaded_issue_reports_by_current_user()
            data = self._transform_data(res.get("issue_reports", [])) if res.get("ok") else []
            self.list_view_my_reports.set_reports(data, callbacks={})
        except: self.list_view_my_reports.set_reports([], callbacks={})

    def _load_support_votes(self):
        try:
            res = ActivityHistoryController.activity_history_by_support_voted_issue_reports_by_current_user()
            data = self._transform_data(res.get("issue_reports", [])) if res.get("ok") else []
            self.list_view_support.set_reports(data, callbacks={})
        except: self.list_view_support.set_reports([], callbacks={})

    def _load_solution_votes(self):
        try:
            res = ActivityHistoryController.activity_history_by_solution_voted_by_current_user()
            data = self._transform_data(res.get("issue_reports", [])) if res.get("ok") else []
            self.list_view_solution.set_reports(data, callbacks={})
        except: self.list_view_solution.set_reports([], callbacks={})

    def _load_comments(self):
        self.list_view_comments.controls.clear()
        try:
            comments = CommentController.get_all_comment_by_current_user()
            
            if not comments:
                self._show_empty_comments()
            else:
                user_name = self.current_user.get_name() if self.current_user else "Pengguna"
                
                for com in comments:
                    report_title = f"Laporan #{com.get_issue_report_id()}"
                    try:
                        ir = IssueReportController.get_issue_report_detail(com.get_issue_report_id())
                        if ir: 
                            report_title = ir.get_title()
                    except: 
                        pass

                    self.list_view_comments.controls.append(
                        self._build_comment_card(com, user_name, report_title)
                    )
            
            self.list_view_comments.update()
        except Exception as e:
            print(f"Error loading comments: {e}")
            self._show_empty_comments()
            self.list_view_comments.update()

    def _build_comment_card(self, comment, user_name, report_title):
        issue_id = comment.get_issue_report_id()

        return ft.Container(
            padding=PADDING["lg"],
            border=ft.border.all(1, NEUTRALS[200]),
            border_radius=RADIUS["md"],
            bgcolor=BASE["white"],
            content=ft.Column(
                spacing=12,
                controls=[
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Row(
                                spacing=10,
                                controls=[
                                    ft.CircleAvatar(
                                        foreground_image_src="assets/images/default_profile.png",
                                        radius=16,
                                        bgcolor=PRIMARY[100],
                                        content=ft.Icon(ft.Icons.PERSON, size=16, color=PRIMARY[600])
                                    ),
                                    ft.Column(
                                        spacing=0,
                                        controls=[
                                            ft.Text(user_name, style=TEXT_STYLE["t6"], color=NEUTRALS[800]),
                                        ]
                                    )
                                ]
                            ),
                            ft.IconButton(
                                icon=ft.Icons.DELETE_OUTLINED,
                                icon_color=ERROR[500],
                                tooltip="Hapus Komentar",
                                icon_size=20,
                                on_click=lambda e: self._delete_comment(comment.get_id())
                            )
                        ]
                    ),
                    ft.Divider(height=1, color=NEUTRALS[100]),
                    
                    ft.Text(f"Mengomentari: {report_title}", size=12, color=PRIMARY[600], weight=ft.FontWeight.BOLD),
                    ft.Text(comment.get_content(), style=TEXT_STYLE["p3"], color=NEUTRALS[600]),
                    
                    ft.Row(
                        alignment=ft.MainAxisAlignment.END,
                        controls=[
                            ft.Text(str(comment.get_upload_time())[:16], size=10, color=NEUTRALS[400]),
                            ft.TextButton(
                                "Lihat Detail",
                                style=ft.ButtonStyle(color=PRIMARY[500]),
                                icon=ft.Icons.ARROW_FORWARD,
                                icon_color=PRIMARY[500],
                                on_click=lambda e: self._open_report_dialog(issue_id)
                            )
                        ]
                    )
                ]
            )
        )

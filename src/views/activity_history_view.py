import flet as ft
from views.components.header import HeaderProfileOnly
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
    
        # --- HEADER ---
        self.header = HeaderProfileOnly(
            page=page
        )

        self.list_view_my_reports = IssueReportListView(page, [], on_detail_click=self._handle_detail_update)
        self.list_view_support = IssueReportListView(page, [], on_detail_click=self._handle_detail_update)
        self.list_view_solution = IssueReportListView(page, [], on_detail_click=self._handle_detail_update)
        
        self.list_view_comments = ft.ListView(
            expand=True,
            spacing=16,
            padding=ft.padding.only(bottom=24)
        )

        self.tabs = ft.Tabs(
            selected_index=0,
            animation_duration=300,
            indicator_color=SECONDARY[500],
            label_color=SECONDARY[500],
            unselected_label_color=NEUTRALS[400],
            divider_color="transparent",
            on_change=self._on_tab_change,
            tabs=[
                ft.Tab(
                    text="Laporan Saya", 
                    icon=ft.Icons.DESCRIPTION_OUTLINED,
                    content=ft.Container(padding=ft.padding.only(top=20), content=self.list_view_my_reports)
                ),
                ft.Tab(
                    text="Komentar", 
                    icon=ft.Icons.CHAT_BUBBLE_OUTLINE,
                    content=ft.Container(padding=ft.padding.only(top=20), content=self.list_view_comments)
                ),
                ft.Tab(
                    text="Support Vote", 
                    icon=ft.Icons.ARROW_CIRCLE_UP,
                    content=ft.Container(padding=ft.padding.only(top=20), content=self.list_view_support)
                ),
                ft.Tab(
                    text="Solution Vote", 
                    icon=ft.Icons.THUMB_UP,
                    content=ft.Container(padding=ft.padding.only(top=20), content=self.list_view_solution)
                ),
            ]
        )

        # Layout
        self.content = ft.Container(
            expand=True,
            bgcolor="white",
            padding=ft.padding.only(left = SPACING['md']),
            content=ft.Column(
                expand=True,
                spacing=SPACING["lg"],
                controls=[
                    self.header, 
                    
                    ft.Column(
                        spacing=4,
                        controls=[
                            ft.Text("Riwayat Aktivitas", style=TEXT_STYLE["t2"], color=NEUTRALS[800]),
                        ]
                    ),
                    ft.Container(
                        expand=True,
                        bgcolor=NEUTRALS[50],
                        border_radius=RADIUS["lg"],
                        padding=PADDING["lg"],
                        content=self.tabs
                    )
                ]
            )
        )
        self._load_my_reports()

    def _on_tab_change(self, e):
        self._reload_current_tab()

    def _handle_detail_update(self, *_):
        self._reload_current_tab()

    def _reload_current_tab(self):
        idx = self.tabs.selected_index
        if idx == 0: self._load_my_reports()
        elif idx == 1: self._load_comments()
        elif idx == 2: self._load_support_votes()
        elif idx == 3: self._load_solution_votes()
        self.update()

    def _handle_list_action(self, action_callable):
        try:
            res = action_callable()
            if isinstance(res, dict) and not res.get("ok", True):
                raise Exception(res.get("message", "Aksi gagal"))
            self._reload_current_tab()
        except Exception as e:
            self.page.snack_bar = ft.SnackBar(ft.Text(f"Gagal: {str(e)}"), bgcolor=ERROR[500])
            self.page.snack_bar.open = True
            self.page.update()

    def _delete_comment(self, comment_id):
        self._handle_list_action(lambda: ActivityHistoryController.remove_comment(comment_id))

    def _open_report_dialog(self, report_id):
         if not report_id: return
         try:
            report = IssueReportController.get_issue_report_detail(report_id)
            current_user_id = self.current_user.get_id() if self.current_user else None
            is_owner = (current_user_id and report.get_user_id() == current_user_id)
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
            open_detail_dialog(self.page, report_data, self._handle_detail_update)
         except Exception as e:
            print(e)

    def _transform_data(self, raw_reports):
        current_user = SessionController.get_user()
        current_user_role = current_user.get_role() if current_user else "guest"
        current_user_id = current_user.get_id() if current_user else None
        current_user_profile_picture = current_user.get_image_path() if (current_user and hasattr(current_user, "get_image_path")) else ""

        transformed = []
        for r in raw_reports:
            item = r if isinstance(r, dict) else r.to_api_dict()
            transformed.append({
                "id": item.get("id"),
                "reporter_id": item.get("user_id"),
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
                "is_owner": True,
                "user_role": current_user_role,
                "current_user_id": current_user_id,
                "current_user_profile_picture": current_user_profile_picture,
            })

        def make_support_cb(iid):
            return lambda: self._handle_list_action(lambda: ActivityHistoryController.toggle_support_vote(iid))
            
        def make_sol_up_cb(iid):
            return lambda: self._handle_list_action(lambda: ActivityHistoryController.up_vote_solution_vote(iid))

        def make_sol_down_cb(iid):
            return lambda: self._handle_list_action(lambda: ActivityHistoryController.down_vote_solution_vote(iid))

        wrapped = []
        for tr in transformed:
            iid = tr.get("id")
            wrapped.append({
                **tr,
                "on_support": make_support_cb(iid),
                "on_solution_up": make_sol_up_cb(iid),
                "on_solution_down": make_sol_down_cb(iid),
            })
        
        return wrapped

    def _load_my_reports(self):
        self.list_view_my_reports.content.controls.clear()
        try:
            res = ActivityHistoryController.activity_history_by_uploaded_issue_reports_by_current_user()
            data = []
            if res.get("ok"):
                data = self._transform_data(res.get("issue_reports", []))

            if not data:
                self.list_view_my_reports.content.controls.append(
                    ft.Container(alignment=ft.alignment.center, padding=20, content=ft.Text("Belum ada laporan", color=NEUTRALS[400]))
                )
            else:
                self.list_view_my_reports.set_reports(data, callbacks={}, on_detail_click=self._handle_detail_update)
            
            try:
                self.list_view_my_reports.update()
            except Exception:
                pass
        except Exception:
            try:
                self.list_view_my_reports.update()
            except Exception:
                pass

    def _load_support_votes(self):
        self.list_view_support.content.controls.clear()
        try:
            res = ActivityHistoryController.activity_history_by_support_voted_issue_reports_by_current_user()
            data = []
            if res.get("ok"):
                data = self._transform_data(res.get("issue_reports", []))

            if not data:
                self.list_view_support.content.controls.append(
                    ft.Container(alignment=ft.alignment.center, padding=20, content=ft.Text("Belum ada support yang diberikan", color=NEUTRALS[400]))
                )
            else:
                self.list_view_support.set_reports(data, callbacks={}, on_detail_click=self._handle_detail_update)
            self.list_view_support.update()
            try:
                self.list_view_support.update()
            except:
                pass
        except Exception:
            try:
                self.list_view_support.update()
            except:
                pass

    def _load_solution_votes(self):
        self.list_view_solution.content.controls.clear()
        try:
            res = ActivityHistoryController.activity_history_by_solution_voted_by_current_user()
            data = []
            if res.get("ok"):
                data = self._transform_data(res.get("issue_reports", []))

            if not data:
                self.list_view_solution.content.controls.append(
                    ft.Container(alignment=ft.alignment.center, padding=20, content=ft.Text("Belum ada solusi yang di-vote", color=NEUTRALS[400]))
                )
            else:
                self.list_view_solution.set_reports(data, callbacks={}, on_detail_click=self._handle_detail_update)
            try:
                self.list_view_solution.update()
            except:
                pass
        except Exception:
            try:
                self.list_view_solution.update()
            except:
                pass

    def _load_comments(self):
        self.list_view_comments.controls.clear()
        try:
            comments = CommentController.get_all_comment_by_current_user()
            if not comments: 
                self.list_view_comments.controls.append(
                    ft.Container(alignment=ft.alignment.center, padding=20, content=ft.Text("Belum ada komentar", color=NEUTRALS[400]))
                )            
            else:
                for com in comments:
                    report_title = f"Laporan #{com.get_issue_report_id()}"
                    try:
                        ir = IssueReportController.get_issue_report_detail(com.get_issue_report_id())
                        if ir: report_title = ir.get_title()
                    except: pass
                    # Get sender name and profile picture from comment object
                    sender_name = com.get_sender_name() or "Pengguna"
                    sender_pp = com.get_sender_profile_picture()
                    self.list_view_comments.controls.append(self._build_comment_card(com, sender_name, sender_pp, report_title))
            self.list_view_comments.update()
        except Exception as e:
             self.list_view_comments.update()

    def _build_comment_card(self, comment, user_name, user_profile_picture, report_title):
        # PROFILE PICTURE - sama seperti di komentar_detail.py (bulat kecil)
        profile_pic = ft.Container(
            content=(
                ft.Image(
                    src=user_profile_picture,
                    width=36,
                    height=36,
                    border_radius=9999,
                    fit=ft.ImageFit.COVER,
                )
                if user_profile_picture
                else ft.Icon(
                    ft.Icons.ACCOUNT_CIRCLE,
                    size=36,
                    color=NEUTRALS[400],
                )
            ),
            width=36,
            height=36,
            border_radius=9999,
            clip_behavior=ft.ClipBehavior.HARD_EDGE,
        )
        
        return ft.Container(
            padding=PADDING["lg"],
            border=ft.border.all(1, NEUTRALS[200]),
            border_radius=RADIUS["md"],
            bgcolor=BASE["white"],
            content=ft.Column(
                spacing=12,
                controls=[
                    ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN, controls=[
                            ft.Row(spacing=10, controls=[
                                    profile_pic,
                                    ft.Text(user_name, style=TEXT_STYLE["t6"], color=NEUTRALS[800])
                            ]),
                            ft.IconButton(
                                icon=ft.Icons.DELETE_OUTLINED, 
                                icon_color=ERROR[500], 
                                tooltip="Hapus", 
                                icon_size=20, on_click=lambda e: self._delete_comment(comment.get_id()))
                    ]),
                    ft.Divider(height=1, color=NEUTRALS[100]),
                    ft.Text(f"Mengomentari: {report_title}", size=12, color=SECONDARY[500], weight=ft.FontWeight.BOLD),
                    ft.Text(comment.get_content(), style=TEXT_STYLE["p3"], color=NEUTRALS[600]),
                    ft.Row(alignment=ft.MainAxisAlignment.END, controls=[
                            ft.Text(str(comment.get_upload_time())[:16], size=10, color=NEUTRALS[400]),
                            ft.TextButton("Lihat Detail", style=ft.ButtonStyle(color=SECONDARY[500]), icon=ft.Icons.ARROW_FORWARD, icon_color=SECONDARY[500], on_click=lambda e: self._open_report_dialog(comment.get_issue_report_id()))
                    ])
                ]
            )
        )
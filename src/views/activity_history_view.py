import flet as ft
from theme import *
from controllers.activity_history_controller import ActivityHistoryController
from controllers.session_controller import SessionController
from models.dao.issue_report_dao import IssueReportDao

class ActivityHistoryView(ft.Container):
    def __init__(self, page: ft.Page):
        super().__init__()
        self.page = page
        self.expand = True
        self.bgcolor = NEUTRALS[50]
        self.padding = 0
        
        self.current_user = SessionController.get_user()
        
        self.content_area = ft.ListView(
            expand=True, 
            spacing=16, 
            padding=ft.padding.all(24)
        )

        self.content = ft.Column(
            expand=True,
            spacing=0,
            controls=[
                self._build_header(),
                self._build_tabs(),
                ft.Divider(height=1, color=NEUTRALS[200], thickness=1),
                ft.Container(
                    expand=True,
                    content=self.content_area,
                    padding=0 
                )
            ]
        )
        
        self.load_data_uploads(update_view=False)

    def _build_header(self):
        user_name = self.current_user.get_name() if self.current_user else "Tamu"
        role_name = "Warga" 
        
        return ft.Container(
            padding=ft.padding.symmetric(horizontal=24, vertical=16),
            bgcolor=BASE["white"],
            shadow=SHADOWS["elevation_1"],
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Column(
                        spacing=2,
                        controls=[
                            ft.Text("Riwayat Aktivitas", style=TEXT_STYLE["t4"], color=PRIMARY[800]),
                            ft.Text("Jejak kontribusi Anda untuk kota", style=TEXT_STYLE["p4"], color=NEUTRALS[500]),
                        ]
                    ),
                    ft.Container(
                        border_radius=RADIUS["lg"],
                        content=ft.Row(
                            spacing=12,
                            controls=[
                                ft.Column(
                                    horizontal_alignment=ft.CrossAxisAlignment.END,
                                    spacing=0,
                                    controls=[
                                        ft.Text(user_name, style=TEXT_STYLE["t6"], color=NEUTRALS[800]),
                                        ft.Text(role_name, style=TEXT_STYLE["p4"], color=NEUTRALS[500]),
                                    ]
                                ),
                                ft.PopupMenuButton(
                                    content=ft.CircleAvatar(
                                        foreground_image_src="assets/images/default_profile.png",
                                        content=ft.Icon(ft.Icons.PERSON, color=BASE["white"]),
                                        radius=20,
                                        bgcolor=PRIMARY[500]
                                    ),
                                    tooltip="Menu Akun",
                                    items=[
                                        ft.PopupMenuItem(text="Profil Saya", icon=ft.Icons.PERSON),
                                        # Menu Pengaturan Dihapus
                                        ft.PopupMenuItem(), # Divider
                                        ft.PopupMenuItem(
                                            text="Keluar", 
                                            icon=ft.Icons.LOGOUT, 
                                            on_click=lambda e: self._handle_logout()
                                        ),
                                    ]
                                )
                            ]
                        )
                    )
                ]
            )
        )

    def _build_tabs(self):
        return ft.Container(
            bgcolor=BASE["white"],
            padding=ft.padding.symmetric(horizontal=24),
            content=ft.Tabs(
                selected_index=0,
                animation_duration=300,
                indicator_color=PRIMARY[500],
                label_color=PRIMARY[600],
                unselected_label_color=NEUTRALS[400],
                divider_color="transparent",
                on_change=self._handle_tab_change,
                tabs=[
                    ft.Tab(text="Laporan Saya", icon=ft.Icons.DESCRIPTION_OUTLINED),
                    ft.Tab(text="Komentar", icon=ft.Icons.CHAT_BUBBLE_OUTLINE),
                    ft.Tab(text="Dukungan", icon=ft.Icons.THUMB_UP_OUTLINED),
                    ft.Tab(text="Vote Solusi", icon=ft.Icons.HOW_TO_VOTE_OUTLINED),
                ],
            )
        )

    def _build_card(self, title, subtitle, content, badge_text, badge_color, badge_bg, icon, image_path=None):
        card_content = [
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Container(
                        padding=ft.padding.symmetric(horizontal=8, vertical=4),
                        bgcolor=badge_bg,
                        border_radius=RADIUS["sm"],
                        content=ft.Row(
                            spacing=6,
                            controls=[
                                ft.Icon(icon, size=14, color=badge_color),
                                ft.Text(str(badge_text).upper(), size=10, weight=ft.FontWeight.BOLD, color=badge_color)
                            ]
                        )
                    ),
                    ft.Text(str(subtitle), size=12, color=NEUTRALS[400])
                ]
            ),
            ft.Text(str(title), style=TEXT_STYLE["t5"], color=NEUTRALS[800], max_lines=1, overflow=ft.TextOverflow.ELLIPSIS),
        ]

        if image_path:
            card_content.append(
                ft.Container(
                    height=180,
                    width=float("inf"),
                    border_radius=RADIUS["md"],
                    clip_behavior=ft.ClipBehavior.HARD_EDGE,
                    content=ft.Image(
                        src=image_path,
                        fit=ft.ImageFit.COVER,
                        error_content=ft.Container(
                            bgcolor=NEUTRALS[100],
                            alignment=ft.alignment.center,
                            content=ft.Icon(ft.Icons.BROKEN_IMAGE, color=NEUTRALS[400])
                        )
                    )
                )
            )

        card_content.extend([
            ft.Text(str(content), style=TEXT_STYLE["p3"], color=NEUTRALS[600], max_lines=3, overflow=ft.TextOverflow.ELLIPSIS),
            ft.Divider(height=1, color=NEUTRALS[100]),
            ft.Row(
                alignment=ft.MainAxisAlignment.END,
                controls=[
                    ft.TextButton(
                        "Lihat Detail",
                        style=ft.ButtonStyle(color=PRIMARY[500]),
                        icon=ft.Icons.ARROW_FORWARD,
                        icon_color=PRIMARY[500],
                        on_click=lambda e: print(f"Clicked: {title}")
                    )
                ]
            )
        ])

        return ft.Card(
            elevation=0,
            color=BASE["white"],
            content=ft.Container(
                padding=PADDING["lg"],
                border=ft.border.all(1, NEUTRALS[200]),
                border_radius=RADIUS["md"],
                content=ft.Column(spacing=12, controls=card_content)
            )
        )

    def _handle_logout(self):
        SessionController.logout()
        self.page.go("/")

    def _handle_tab_change(self, e):
        idx = e.control.selected_index
        if idx == 0: self.load_data_uploads(True)
        elif idx == 1: self.load_data_comments(True)
        elif idx == 2: self.load_data_supports(True)
        elif idx == 3: self.load_data_solutions(True)

    def _extract(self, obj, key, default=""):
        val = default
        if isinstance(obj, dict):
            val = obj.get(key, default)
        elif hasattr(obj, f"get_{key}"):
            val = getattr(obj, f"get_{key}")()
        elif hasattr(obj, key):
            val = getattr(obj, key)
        return val if val is not None else default

    def _show_empty(self, msg):
        self.content_area.controls.append(
            ft.Container(
                alignment=ft.alignment.center,
                padding=ft.padding.only(top=100),
                content=ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.FOLDER_OPEN_ROUNDED, size=64, color=NEUTRALS[300]),
                        ft.Text(msg, style=TEXT_STYLE["p2"], color=NEUTRALS[400])
                    ]
                )
            )
        )

    def load_data_uploads(self, update_view=True):
        self.content_area.controls.clear()
        try:
            res = ActivityHistoryController.activity_history_by_uploaded_issue_reports_by_current_user()
            data_list = res.get("issue_reports", [])

            if not data_list:
                self._show_empty("Belum ada laporan yang Anda buat.")
            else:
                for item in data_list:
                    title = self._extract(item, "title", "Tanpa Judul")
                    desc = self._extract(item, "description", "")
                    date = str(self._extract(item, "upload_time", ""))[:10]
                    status = self._extract(item, "latest_status", "Terkirim")
                    if isinstance(status, dict): status = status.get("status", "Terkirim")
                    
                    img_path = self._extract(item, "image_path", None)

                    self.content_area.controls.append(
                        self._build_card(title, date, desc, status, PRIMARY[500], PRIMARY[50], ft.Icons.DESCRIPTION, img_path)
                    )
        except Exception:
            self._show_empty("Gagal memuat data.")
        
        if update_view: self.content_area.update()

    def load_data_comments(self, update_view=True):
        self.content_area.controls.clear()
        try:
            res = ActivityHistoryController.activity_history_by_commented_issue_reports_by_current_user()
            data_list = res.get("comments", [])

            if not data_list:
                self._show_empty("Belum ada komentar yang dibuat.")
            else:
                dao = IssueReportDao()
                for item in data_list:
                    content = self._extract(item, "content", "")
                    date = str(self._extract(item, "upload_time", ""))[:16]
                    report_id = self._extract(item, "issue_report_id")
                    
                    report_title = f"Laporan #{report_id}"
                    try:
                        report = dao.get_detail(report_id, self.current_user.get_id())
                        if report: report_title = report.get_title()
                    except: pass

                    self.content_area.controls.append(
                        self._build_card(f"Komentar di: {report_title}", date, f'"{content}"', "Komentar", WARNING[700], WARNING[50], ft.Icons.CHAT)
                    )
        except Exception:
            self._show_empty("Gagal memuat komentar.")
        
        if update_view: self.content_area.update()

    def load_data_supports(self, update_view=True):
        self.content_area.controls.clear()
        try:
            res = ActivityHistoryController.activity_history_by_support_voted_issue_reports_by_current_user()
            data_list = res.get("issue_reports", [])

            if not data_list:
                self._show_empty("Belum ada dukungan yang diberikan.")
            else:
                for item in data_list:
                    title = self._extract(item, "title", "Tanpa Judul")
                    loc = self._extract(item, "location", "-")
                    self.content_area.controls.append(
                        self._build_card(title, f"Lokasi: {loc}", "Anda mendukung laporan ini.", "Didukung", SUCCESS[600], SUCCESS[50], ft.Icons.THUMB_UP)
                    )
        except Exception:
            self._show_empty("Gagal memuat dukungan.")
        
        if update_view: self.content_area.update()

    def load_data_solutions(self, update_view=True):
        self.content_area.controls.clear()
        try:
            res = ActivityHistoryController.activity_history_by_solution_voted_by_current_user()
            data_list = res.get("issue_reports", [])

            if not data_list:
                self._show_empty("Belum ada vote solusi.")
            else:
                for item in data_list:
                    title = self._extract(item, "title", "Tanpa Judul")
                    self.content_area.controls.append(
                        self._build_card(title, "Status Solusi", "Anda telah memberikan suara pada solusi ini.", "Voted", SECONDARY[600], SECONDARY[50], ft.Icons.HOW_TO_VOTE)
                    )
        except Exception:
            self._show_empty("Gagal memuat vote solusi.")
        
        if update_view: self.content_area.update()
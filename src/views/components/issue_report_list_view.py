import flet as ft
from views.components.issue_report_card import IssueReportCard
from controllers.session_controller import SessionController


class IssueReportListView(ft.Container):

    def __init__(self, page, reports, on_detail_click=None):
        super().__init__()
        self.expand = True
        self.page = page
        self.detail_callback = on_detail_click

        self.content = ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=20,
            controls=self._build_cards(reports, callbacks=None),
        )

    def _build_cards(self, reports, callbacks):
        callbacks = callbacks or {}
        current_user = SessionController.get_user()
        default_role = current_user.get_role() if current_user else "guest"
        is_citizen = default_role in ("citizen", "warga")
        current_user_profile_picture = ""
        if current_user and hasattr(current_user, "get_image_path"):
            current_user_profile_picture = current_user.get_image_path() or ""
        current_user_id = current_user.get_id() if current_user else None
        # print(f"[IssueReportListView] Current user: role={default_role}, id={current_user_id}, citizen={is_citizen}")
        controls = []
        for item in reports:
            controls.append(
                IssueReportCard(
                    issue_id=item.get("id"),
                    reporter=item.get("reporter", ""),
                    title=item.get("title", ""),
                    reporter_id = item.get("reporter_id", ""),
                    category=item.get("category", ""),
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
                    user_role=item.get("user_role", default_role),
                    is_logged_in_user=item.get("is_logged_in_user", is_citizen),
                    is_support_active=item.get("current_user_support_voted", 0) == 1,
                    is_solution_up_active=(item.get("current_user_solution_vote_type") == 1),
                    is_solution_down_active=(item.get("current_user_solution_vote_type") == -1),
                    on_support=item.get("on_support", callbacks.get("on_support")),
                    on_comment=item.get("on_comment", callbacks.get("on_comment")),
                    on_solution_up=item.get("on_solution_up", callbacks.get("on_solution_up")),
                    on_solution_down=item.get("on_solution_down", callbacks.get("on_solution_down")),
                    page=self.page,
                    detail_data=item,
                    on_detail_click=self.detail_callback,
                    comments=item.get("comments"),
                    current_user_profile_picture=item.get("current_user_profile_picture", current_user_profile_picture),
                    current_user_id=item.get("current_user_id", current_user_id),
                )
            )
        return controls

    def set_reports(self, reports, callbacks=None, on_detail_click=None):
        if on_detail_click is not None:
            self.detail_callback = on_detail_click
        controls = self._build_cards(reports, callbacks)
        self.content.controls = controls
        try:
            self.update()
        except Exception:
            pass

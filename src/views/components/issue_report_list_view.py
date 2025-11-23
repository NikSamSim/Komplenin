import flet as ft
from views.components.issue_report_card import IssueReportCard
from controllers.issue_report_list_controller import IssueReportListController


class IssueReportListView(ft.Container):

    def __init__(self, reports, refresh_callback=None):
        super().__init__()

        self.expand = True

        # Map controller response fields to card parameters
        def to_card_params(item: dict):
            issue_id = item.get("id")
            # define callbacks which call controller and then refresh
            def on_support():
                resp = IssueReportListController.toggle_support_vote(issue_id)
                if isinstance(resp, dict) and resp.get("ok"):
                    if refresh_callback:
                        refresh_callback()
                return resp

            def on_solution_up():
                resp = IssueReportListController.up_vote_solution_vote(issue_id)
                if isinstance(resp, dict) and resp.get("ok"):
                    if refresh_callback:
                        refresh_callback()
                return resp

            def on_solution_down():
                resp = IssueReportListController.down_vote_solution_vote(issue_id)
                if isinstance(resp, dict) and resp.get("ok"):
                    if refresh_callback:
                        refresh_callback()
                return resp
            return dict(
                reporter=item.get("reporter", ""),
                title=item.get("title", ""),
                description=item.get("description", ""),
                location=item.get("location", ""),
                date=item.get("upload_time", ""),
                image_src=item.get("image_path", ""),
                support_count=item.get("support_vote_count", 0),
                comment_count=item.get("comment_count", 0),
                solution_up_count=item.get("solution_up_vote_count", 0),
                solution_down_count=item.get("solution_down_vote_count", 0),
                is_support_active=item.get("is_support_active", False),
                is_solution_up_active=(item.get("current_solution_vote", 0) == 1),
                is_solution_down_active=(item.get("current_solution_vote", 0) == -1),
                is_owner=False,
                user_role="warga",
                status=item.get("latest_status", ""),
                support_callback=on_support,
                solution_up_callback=on_solution_up,
                solution_down_callback=on_solution_down,
            )

        self.content = ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=20,
            controls=[
                IssueReportCard(**to_card_params(item)) for item in (reports or [])
            ],
        )

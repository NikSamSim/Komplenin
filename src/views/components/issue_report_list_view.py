import flet as ft
from views.components.issue_report_card import IssueReportCard


class IssueReportListView(ft.Container):

    def __init__(self, reports):
        super().__init__()

        self.expand = True

        self.content = ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=20,
            controls=[
                # Buat contoh aja, nanti ada lebih banyak data yang diambil dari entitas
                IssueReportCard(
                    reporter=item["reporter"],
                    title=item["title"],
                    description=item["description"],
                    location=item["location"],
                    date=item["date"],
                    image_src=item["image"],
                )
                for item in reports
            ]
        )

    def set_reports(self, reports, callbacks=None):
        """
        Update the list of reports displayed. `reports` is a list of dicts
        with keys compatible with IssueReportCard. `callbacks` is a dict with
        optional keys: on_support, on_comment, on_solution_up, on_solution_down
        Each callback will be called without args; if controller needs ids,
        use closures when passing callbacks.
        """
        callbacks = callbacks or {}
        controls = []
        for item in reports:
            controls.append(
                IssueReportCard(
                    reporter=item.get("reporter", ""),
                    title=item.get("title", ""),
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
                    user_role=item.get("user_role", "warga"),
                    is_support_active=item.get("current_user_support_voted", False),
                    is_solution_up_active=(item.get("current_user_solution_vote_type") == 1),
                    is_solution_down_active=(item.get("current_user_solution_vote_type") == -1),
                    on_support=item.get("on_support", callbacks.get("on_support")),
                    on_comment=item.get("on_comment", callbacks.get("on_comment")),
                    on_solution_up=item.get("on_solution_up", callbacks.get("on_solution_up")),
                    on_solution_down=item.get("on_solution_down", callbacks.get("on_solution_down")),
                )
            )

        self.content.controls = controls
        try:
            self.update()
        except Exception:
            pass

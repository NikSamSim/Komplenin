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
                    on_detail_click=item.get("on_click")
                )
                for item in reports
            ]
        )

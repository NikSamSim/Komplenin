import flet as ft
from controllers.dashboard_controller import DashboardController
from views.components.header import HeaderWithSearch
from theme import SPACING, NEUTRALS, BASE, RADIUS, SHADOWS, PADDING, TEXT_STYLE, PRIMARY, SUCCESS, WARNING, ERROR, SECONDARY


class DashboardView(ft.Container):
    def __init__(self, page: ft.Page):
        super().__init__()
        self.page = page
        self.expand = True
        self.padding = ft.padding.only(left=PADDING["md"])
        self.bgcolor = BASE["white"]

        # Header
        self.header = HeaderWithSearch(page=page, on_search=None, on_sort=None, on_filter=None)

        # Main content area — scrollable column
        self.controls_area = ft.Column(spacing=SPACING["lg"], expand=False)
        
        # Wrap in scrollable container
        scrollable_content = ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=0,
            controls=[
                self.controls_area
            ]
        )

        # Build layout
        self.content = ft.Column(
            expand=True,
            spacing=SPACING["md"],
            controls=[
                self.header,
                ft.Container(
                    expand=True,
                    bgcolor=NEUTRALS[50],
                    border_radius=RADIUS["lg"],
                    padding=PADDING["lg"],
                    content=scrollable_content
                )
            ]
        )

        self.load_dashboard()

    def load_dashboard(self):
        try:
            data = DashboardController.get_dashboard_data()
        except PermissionError as e:
            # Jika access denied, tampilkan pesan error
            self.controls_area.controls = [ft.Text(f"Akses Ditolak: {str(e)}", color="red")]
            try:
                self.update()
            except Exception:
                pass
            return
        except Exception as e:
            print(f"[DASHBOARD ERROR] {e}")
            import traceback
            traceback.print_exc()
            self.controls_area.controls = [ft.Text(f"Gagal memuat data dashboard: {str(e)}", color="red")]
            try:
                self.update()
            except Exception as err:
                print(f"[UPDATE ERROR] {err}")
            return

        # top stats
        stats_row = ft.Row(spacing=SPACING["md"], controls=[], wrap=True)
        stats_row.controls.append(self._stat_card("Total Laporan", str(data.get("total_reports", 0)), PRIMARY[500]))

        # Section: Status & Kategori
        status_section = ft.Container(
            bgcolor=BASE["white"],
            border_radius=RADIUS["md"],
            padding=PADDING["lg"],
            border=ft.border.all(1, NEUTRALS[200]),
            content=ft.Row(
                spacing=SPACING["lg"],
                controls=[],
                expand=True,
                vertical_alignment=ft.CrossAxisAlignment.START
            )
        )
        
        # status distribution list dengan warna
        status_list = ft.Column(spacing=SPACING["sm"], expand=True, controls=[ft.Text("Status", style=TEXT_STYLE["t5"], color=PRIMARY[500])])
        status_colors = [PRIMARY[500], SUCCESS[500], WARNING[500], ERROR[500], SECONDARY[500], NEUTRALS[500]]
        for idx, s in enumerate(data.get("status_distribution", [])):
            color = status_colors[idx % len(status_colors)]
            status_item = ft.Container(
                padding=ft.padding.symmetric(horizontal=PADDING["md"], vertical=PADDING["sm"]),
                bgcolor=ft.Colors.with_opacity(0.1, color),
                border_radius=RADIUS["md"],
                border=ft.border.all(1, color),
                content=ft.Row([
                    ft.Container(width=8, height=8, bgcolor=color, border_radius=RADIUS["sm"]),
                    ft.Text(f"{s.get('status')}: {s.get('count')}", style=TEXT_STYLE["p2"], color=NEUTRALS[800], expand=True)
                ], spacing=PADDING["md"], vertical_alignment=ft.CrossAxisAlignment.CENTER)
            )
            status_list.controls.append(status_item)

        # category distribution list dengan warna
        cat_list = ft.Column(spacing=SPACING["sm"], expand=True, controls=[ft.Text("Kategori", style=TEXT_STYLE["t5"], color=PRIMARY[500])])
        for idx, c in enumerate(data.get("category_distribution", [])):
            color = status_colors[idx % len(status_colors)]
            cat_item = ft.Container(
                padding=ft.padding.symmetric(horizontal=PADDING["md"], vertical=PADDING["sm"]),
                bgcolor=ft.Colors.with_opacity(0.1, color),
                border_radius=RADIUS["md"],
                border=ft.border.all(1, color),
                content=ft.Row([
                    ft.Container(width=8, height=8, bgcolor=color, border_radius=RADIUS["sm"]),
                    ft.Text(f"{c.get('category')}: {c.get('count')}", style=TEXT_STYLE["p2"], color=NEUTRALS[800], expand=True)
                ], spacing=PADDING["md"], vertical_alignment=ft.CrossAxisAlignment.CENTER)
            )
            cat_list.controls.append(cat_item)

        status_section.content.controls = [status_list, cat_list]

        # recent reports dengan styling
        recent = ft.Column(spacing=SPACING["sm"], controls=[ft.Text("Laporan Terbaru", style=TEXT_STYLE["t5"], color=PRIMARY[500])])
        for r in data.get("recent_reports", []):
            recent_item = ft.Container(
                padding=PADDING["lg"],
                bgcolor=NEUTRALS[50],
                border_radius=RADIUS["md"],
                border=ft.border.all(1, NEUTRALS[200]),
                content=ft.Column([
                    ft.Text(r.get("title", ""), style=TEXT_STYLE["t6"], color=PRIMARY[500], max_lines=2),
                    ft.Text(f"{r.get('reporter_name','')} • {str(r.get('upload_time') or '')[:10]}", style=TEXT_STYLE["p3"], color=NEUTRALS[500]),
                    ft.Container(
                        padding=ft.padding.symmetric(horizontal=PADDING["md"], vertical=PADDING["sm"]),
                        bgcolor=ft.Colors.with_opacity(0.1, SUCCESS[500]),
                        border_radius=RADIUS["sm"],
                        content=ft.Text(f"Status: {r.get('latest_status','')}", style=TEXT_STYLE["p4"], color=SUCCESS[700], size=11)
                    )
                ], spacing=SPACING["sm"])
            )
            recent.controls.append(recent_item)

        # monthly counts dengan visual bar chart
        months = data.get("monthly_counts", [])
        max_count = max([m.get("count", 0) for m in months], default=1) or 1
        month_row = ft.Row(spacing=SPACING["sm"], wrap=True, expand=False)
        month_names = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
        month_colors = [PRIMARY[500], SUCCESS[500], WARNING[500], ERROR[500], SECONDARY[500], PRIMARY[400], SUCCESS[400], WARNING[400], ERROR[400], SECONDARY[400], PRIMARY[300], SUCCESS[300]]
        
        for idx, m in enumerate(months):
            count = m.get("count", 0)
            month_name = month_names[idx] if idx < len(month_names) else str(idx + 1)
            bar_height = 100 if max_count == 0 else (count / max_count) * 100
            color = month_colors[idx % len(month_colors)]
            
            month_item = ft.Column(
                spacing=SPACING["sm"],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(
                        width=30,
                        height=max(10, bar_height),
                        bgcolor=color,
                        border_radius=ft.border_radius.only(top_left=RADIUS["sm"], top_right=RADIUS["sm"])
                    ),
                    ft.Text(month_name, style=TEXT_STYLE["p3"], size=10),
                    ft.Text(str(count), style=TEXT_STYLE["p4"], size=9, color=NEUTRALS[500])
                ]
            )
            month_row.controls.append(month_item)

        # Section: Monthly Chart
        chart_section = ft.Container(
            bgcolor=BASE["white"],
            border_radius=RADIUS["md"],
            padding=PADDING["lg"],
            border=ft.border.all(1, NEUTRALS[200]),
            content=ft.Column([
                ft.Text("Grafik Bulanan (Jumlah laporan per bulan)", style=TEXT_STYLE["t5"], color=PRIMARY[500]),
                ft.Container(height=SPACING["sm"]),
                ft.Container(
                    content=month_row,
                    padding=PADDING["md"],
                    bgcolor=NEUTRALS[50],
                    border_radius=RADIUS["md"]
                )
            ], spacing=SPACING["md"])
        )

        # Section: Recent Reports
        recent_section = ft.Container(
            bgcolor=BASE["white"],
            border_radius=RADIUS["md"],
            padding=PADDING["lg"],
            border=ft.border.all(1, NEUTRALS[200]),
            content=recent
        )

        # Assemble all sections
        self.controls_area.controls = [
            ft.Container(height=SPACING["sm"]),  # Top spacing
            ft.Container(
                content=stats_row,
                padding=ft.padding.symmetric(vertical=SPACING["sm"])
            ),
            ft.Container(height=SPACING["md"]),
            status_section,
            ft.Container(height=SPACING["md"]),
            chart_section,
            ft.Container(height=SPACING["md"]),
            recent_section,
            ft.Container(height=SPACING["lg"])  # Bottom spacing
        ]

        try:
            self.page.update()
        except Exception as err:
            print(f"[PAGE UPDATE ERROR] {err}")
            try:
                self.update()
            except Exception as err2:
                print(f"[CONTAINER UPDATE ERROR] {err2}")

    def _stat_card(self, label: str, value: str, color: str = PRIMARY[500]):
        return ft.Container(
            padding=ft.padding.all(16),
            bgcolor=ft.Colors.with_opacity(0.1, color),
            border_radius=RADIUS["md"],
            border=ft.border.all(2, color),
            content=ft.Column([
                ft.Text(label, style=TEXT_STYLE["p2"], color=NEUTRALS[600]),
                ft.Text(value, style=TEXT_STYLE["t3"], color=color, weight="bold")
            ], spacing=4)
        )
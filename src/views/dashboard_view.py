import flet as ft
from controllers.dashboard_controller import DashboardController
from views.components.header import HeaderProfileOnly
from theme import SPACING, NEUTRALS, BASE, RADIUS, SHADOWS, PADDING, TEXT_STYLE, PRIMARY, SUCCESS, WARNING, ERROR, SECONDARY
import math


class DashboardView(ft.Container):
    def __init__(self, page: ft.Page):
        super().__init__()
        self.page = page
        self.expand = True
        self.padding = 0
        self.bgcolor = NEUTRALS[50]

        # Header
        self.header = HeaderProfileOnly(page=page)

        # Main content area — scrollable column
        self.controls_area = ft.Column(spacing=SPACING["md"], expand=False)
        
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
            spacing=0,
            controls=[
                self.header,
                ft.Container(
                    expand=True,
                    bgcolor=NEUTRALS[50],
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
            self.controls_area.controls = [ft.Text(f"Akses Ditolak: {str(e)}", color=ERROR[500])]
            try:
                self.update()
            except Exception:
                pass
            return
        except Exception as e:
            print(f"[DASHBOARD ERROR] {e}")
            import traceback
            traceback.print_exc()
            self.controls_area.controls = [ft.Text(f"Gagal memuat data dashboard: {str(e)}", color=ERROR[500])]
            try:
                self.update()
            except Exception as err:
                print(f"[UPDATE ERROR] {err}")
            return

        # === TOP STATS CARDS ===
        status_dist = data.get("status_distribution", [])
        total_reports = data.get("total_reports", 0)
        
        # Mapping status dari database ke label UI - data langsung dari backend
        stats_map = {}
        
        # Populate stats_map dari status_distribution yang kembali dari database
        for s in status_dist:
            status = s.get("status", "")
            count = s.get("count", 0)
            # Use status langsung dari database sebagai key
            stats_map[status] = count
        
        stats_row = ft.Row(
            spacing=SPACING["md"],
            controls=[],
            wrap=True,
            scroll=ft.ScrollMode.AUTO
        )
        
        # Hanya ambil 5 status yang spesifik dengan huruf pertama kapital
        status_order = [
            "diterima",
            "sedang diverifikasi",
            "diteruskan ke dinas terkait",
            "dalam pengerjaan",
            "solusi telah diimplementasikan"
        ]
        
        color_map = {
            "diterima": PRIMARY[500],
            "sedang diverifikasi": SECONDARY[500],
            "diteruskan ke dinas terkait": WARNING[500],
            "dalam pengerjaan": SUCCESS[500],
            "solusi telah diimplementasikan": SUCCESS[400]
        }
        
        # Build stat cards hanya untuk 5 status yang ditentukan
        stat_cards_data = []
        for status_key in status_order:
            # Cari count dari stats_map (case-insensitive)
            count = 0
            for key, val in stats_map.items():
                if key.lower() == status_key.lower():
                    count = val
                    break
            
            # Capitalize setiap kata pertama
            label = " ".join(word.capitalize() for word in status_key.split())
            color = color_map.get(status_key, PRIMARY[500])
            stat_cards_data.append((label, count, color))
        
        for label, value, color in stat_cards_data:
            stats_row.controls.append(self._stat_card(label, str(value), color))

        # === CHART SECTION - BAR CHART VERTIKAL (RATA BAWAH) ===
        months = data.get("monthly_counts", [])
        max_count = max([m.get("count", 0) for m in months], default=1) or 1
        month_names = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Des"]
        
        # Warna-warna beragam untuk setiap bulan (lebih berwarna-warni)
        bar_colors = [
            PRIMARY[500],      # Biru - Jan
            PRIMARY[400],      # Biru muda - Feb
            SECONDARY[500],    # Ungu - Mar
            SECONDARY[400],    # Ungu muda - Apr
            SUCCESS[500],      # Hijau - Mei
            SUCCESS[400],      # Hijau muda - Jun
            WARNING[500],      # Orange - Jul
            WARNING[400],      # Orange muda - Aug
            ERROR[500],        # Merah - Sep
            ERROR[400],        # Merah muda - Okt
            "#9C27B0",         # Deep purple - Nov
            "#00BCD4"          # Cyan - Des
        ]
        
        month_bars = []
        for idx, m in enumerate(months):
            count = m.get("count", 0)
            month_name = month_names[idx] if idx < len(month_names) else str(idx + 1)
            bar_height = 150 if max_count == 0 else (count / max_count) * 150
            
            # Gunakan warna dari array (cycling jika perlu)
            color = bar_colors[idx % len(bar_colors)]
            
            # Column dengan bar di bawah, text di atas
            bar_col = ft.Column(
                spacing=4,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(
                        width=40,
                        height=max(20, bar_height),
                        bgcolor=color,
                        border_radius=ft.border_radius.only(top_left=RADIUS["sm"], top_right=RADIUS["sm"]),
                        alignment=ft.alignment.top_center,
                        content=ft.Text(str(count), size=11, color=BASE["white"], weight="bold")
                    ),
                    ft.Text(month_name, size=11, color=NEUTRALS[600])
                ]
            )
            month_bars.append(bar_col)
        
        # Tabs for chart filtering
        chart_tabs = ft.Row(
            spacing=SPACING["md"],
            controls=[
                ft.Container(
                    padding=ft.padding.symmetric(horizontal=PADDING["md"], vertical=PADDING["sm"]),
                    bgcolor=BASE["white"],
                    border_radius=RADIUS["md"],
                    content=ft.Text("Total Laporan Masuk", size=13, color=NEUTRALS[800], weight="medium")
                )
            ]
        )
        
        # Container untuk chart dengan bar RATA BAWAH
        chart_container = ft.Container(
            expand=True,
            padding=PADDING["md"],
            bgcolor=NEUTRALS[50],
            border_radius=RADIUS["md"],
            content=ft.Row(
                spacing=SPACING["sm"],
                alignment=ft.MainAxisAlignment.START,
                vertical_alignment=ft.CrossAxisAlignment.END, 
                controls=month_bars,
                scroll=ft.ScrollMode.AUTO
            )
        )
        
        chart_section = ft.Container(
            bgcolor=BASE["white"],
            border_radius=RADIUS["lg"],
            padding=PADDING["md"],
            height=350,
            content=ft.Column([
                chart_tabs,
                ft.Container(height=4),
                chart_container
            ], spacing=SPACING["sm"], expand=True)
        )

        # === LAPORAN TERBARU ===
        recent_reports = data.get("recent_reports", [])
        
        laporan_terbaru = ft.Container(
            bgcolor=BASE["white"],
            border_radius=RADIUS["lg"],
            padding=PADDING["xl"],
            width=300,
            height=350,
            content=ft.Column([
                ft.Text("Laporan Terbaru", style=TEXT_STYLE["t5"], color=NEUTRALS[800]),
                ft.Container(height=SPACING["sm"]),
                ft.Column([
                    self._laporan_item(
                        r.get("title", "Tidak ada judul")[:30] + "..." if len(r.get("title", "")) > 30 else r.get("title", "Tidak ada judul"), 
                        r.get("reporter_name", "Unknown"),
                        report_id=r.get("id")
                    )
                    for r in recent_reports[:5]
                ], spacing=SPACING["sm"], scroll=ft.ScrollMode.AUTO) if recent_reports else ft.Text("Tidak ada laporan terbaru", color=NEUTRALS[400], size=13)
            ])
        )

        # ROW: Chart + Laporan Terbaru
        chart_and_reports_row = ft.Row([
            chart_section,
            laporan_terbaru
        ], spacing=SPACING["md"], vertical_alignment=ft.CrossAxisAlignment.START)

        # === KINERJA PEMERINTAH - DONUT CHART PROPER ===
        kinerja_data = [
            ("Sedang Berjalan", "52.1%", WARNING[500], 0.521),
            ("Otomatis Ditutup", "28.8%", NEUTRALS[800], 0.288),
            ("Memuaskan", "13.9%", SUCCESS[500], 0.139),
            ("Tidak Memuaskan", "11.2%", ERROR[500], 0.112),
        ]
        
        donut_size = 200
        donut_thickness = 40
        
        # Create proper donut chart dengan 4 warna solid
        # Menggunakan rotating containers untuk membuat segmen
        donut_chart = ft.Stack([
            # Segment 1: Sedang Berjalan (Kuning) - 52.1% = 187°
            ft.Container(
                width=donut_size,
                height=donut_size,
                border_radius=donut_size / 2,
                bgcolor=WARNING[500],
                alignment=ft.alignment.center,
                content=ft.Container(
                    width=donut_size - (donut_thickness * 2),
                    height=donut_size - (donut_thickness * 2),
                    border_radius=(donut_size - (donut_thickness * 2)) / 2,
                    bgcolor=BASE["white"]
                )
            ),
            # Overlay untuk membuat segmen (simulate dengan clip)
            ft.Container(
                width=donut_size,
                height=donut_size,
                border_radius=donut_size / 2,
                content=ft.Stack([
                    # Top half - split colors
                    ft.Container(
                        width=donut_size,
                        height=donut_size / 2,
                        bgcolor=WARNING[500]
                    ),
                    # Bottom left - Otomatis Ditutup
                    ft.Container(
                        width=donut_size / 2,
                        height=donut_size / 2,
                        top=donut_size / 2,
                        left=0,
                        bgcolor=NEUTRALS[800]
                    ),
                    # Bottom right mixed - Memuaskan + Tidak Memuaskan
                    ft.Container(
                        width=donut_size / 2,
                        height=donut_size / 2,
                        top=donut_size / 2,
                        left=donut_size / 2,
                        content=ft.Column([
                            ft.Container(height=donut_size / 4, bgcolor=SUCCESS[500]),
                            ft.Container(height=donut_size / 4, bgcolor=ERROR[500])
                        ], spacing=0)
                    )
                ])
            ),
            # Inner white circle
            ft.Container(
                width=donut_size,
                height=donut_size,
                alignment=ft.alignment.center,
                content=ft.Container(
                    width=donut_size - (donut_thickness * 2),
                    height=donut_size - (donut_thickness * 2),
                    border_radius=(donut_size - (donut_thickness * 2)) / 2,
                    bgcolor=BASE["white"]
                )
            )
        ])
        
        kinerja_section = ft.Container(
            bgcolor=BASE["white"],
            border_radius=RADIUS["lg"],
            padding=PADDING["xl"],
            expand=True,
            height=450,
            content=ft.Column([
                ft.Text("Kinerja Pemerintah", style=TEXT_STYLE["t5"], color=NEUTRALS[800]),
                ft.Container(height=SPACING["md"]),
                ft.Container(
                    content=donut_chart,
                    alignment=ft.alignment.center
                ),
                ft.Container(height=SPACING["lg"]),
                ft.Column([
                    self._legend_item(label, percentage, color)
                    for label, percentage, color, _ in kinerja_data
                ], spacing=SPACING["sm"])
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
        )

        # === KATEGORI LAPORAN - BAR CHART DENGAN LABEL SAMPING ===
        cat_dist = data.get("category_distribution", [])
        max_cat_count = max([c.get("count", 0) for c in cat_dist], default=1) or 1
        
        cat_colors = [PRIMARY[400], PRIMARY[600], SECONDARY[500], SUCCESS[500], WARNING[500], ERROR[500]]
        
        cat_bars = []
        
        for idx, c in enumerate(cat_dist):
            count = c.get("count", 0)
            category = c.get("category", "Unknown")
            bar_height = 200 if max_cat_count == 0 else (count / max_cat_count) * 200
            color = cat_colors[idx % len(cat_colors)]
            
            cat_short = category[:10] + ".." if len(category) > 10 else category
            
            # Column dengan bar di bawah, angka di atas (seperti monthly chart)
            bar_col = ft.Column(
                spacing=4,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(
                        width=60,
                        height=max(40, bar_height),
                        bgcolor=color,
                        border_radius=ft.border_radius.only(top_left=RADIUS["md"], top_right=RADIUS["md"]),
                        alignment=ft.alignment.top_center,
                        content=ft.Text(str(count), size=11, color=BASE["white"], weight="bold")
                    ),
                    ft.Text(cat_short, size=11, color=NEUTRALS[600], text_align=ft.TextAlign.CENTER, width=60)
                ]
            )
            cat_bars.append(bar_col)
        
        # Chart area dengan bar rata bawah
        cat_chart_area = ft.Container(
            height=220,
            content=ft.Row(
                spacing=SPACING["md"],
                alignment=ft.MainAxisAlignment.START,
                vertical_alignment=ft.CrossAxisAlignment.END,  # RATA BAWAH!!!
                controls=cat_bars,
                scroll=ft.ScrollMode.AUTO
            )
        )
        
        kategori_section = ft.Container(
            bgcolor=BASE["white"],
            expand=True,
            alignment=ft.alignment.center,
            border_radius=RADIUS["lg"],
            padding=PADDING["xl"],
            height=450,
            content=ft.Column([
                ft.Text("Kategori Laporan", style=TEXT_STYLE["t5"], color=NEUTRALS[800]),
                ft.Container(height=SPACING["sm"]),
                cat_chart_area
            ])
        )

        # === ASSEMBLE ALL ===
        self.controls_area.controls = [
            ft.Container(height=4),
            stats_row,
            ft.Container(height=4),
            chart_and_reports_row,
            ft.Container(height=4),
            ft.Row([
                kinerja_section,
                kategori_section
            ], spacing=SPACING["sm"]),
            ft.Container(height=4)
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
        """Create a stat card with icon - FIXED WIDTH"""
        return ft.Container(
            width=210,  # FIXED WIDTH untuk semua card
            height=110,  # FIXED HEIGHT
            padding=PADDING["lg"],
            bgcolor=BASE["white"],
            border_radius=RADIUS["lg"],
            content=ft.Column([
                ft.Row([
                    ft.Container(
                        content=ft.Text(label, style=TEXT_STYLE["p3"], color=NEUTRALS[600], size=12, max_lines=2),
                        expand=True
                    ),
                    ft.Icon(ft.Icons.TRENDING_UP, size=20, color=color)
                ]),
                ft.Text(value, style=TEXT_STYLE["t2"], color=NEUTRALS[900], weight="bold")
            ], spacing=SPACING["sm"])
        )
    
    def _legend_item(self, label: str, percentage: str, color: str):
        """Create legend item for donut chart"""
        return ft.Row([
            ft.Container(width=16, height=16, bgcolor=color, border_radius=2),
            ft.Text(label, size=13, color=NEUTRALS[700], expand=True),
            ft.Text(percentage, size=13, color=NEUTRALS[700], weight="bold")
        ], spacing=SPACING["sm"])
    
    def _laporan_item(self, title: str, subtitle: str, report_id: int = None):
        """Create laporan list item dengan onClick untuk navigate ke detail"""
        def on_click(e):
            if report_id:
                # Navigate ke halaman detail laporan
                from views.components.issue_report_detail_view import IssueReportDetailView
                detail_view = IssueReportDetailView(page=self.page, issue_report_id=report_id)
                self.page.clean()
                self.page.add(detail_view)
                self.page.update()
        
        return ft.Container(
            padding=ft.padding.symmetric(vertical=PADDING["sm"], horizontal=PADDING["sm"]),
            on_click=on_click,
            ink=True,
            border_radius=RADIUS["sm"],
            content=ft.Row([
                ft.Column([
                    ft.Text(title, size=12, color=NEUTRALS[800], max_lines=1, weight="w500"),
                    ft.Text(subtitle, size=10, color=NEUTRALS[500])
                ], spacing=2, expand=True),
                # ft.Icon(ft.Icons.CHEVRON_RIGHT, size=18, color=NEUTRALS[400])
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, vertical_alignment=ft.CrossAxisAlignment.CENTER),
            data=report_id
        )